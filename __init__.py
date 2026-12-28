"""Aixy setup commands for Hermes Agent.

Importing or registering this plugin never reads credentials, changes configuration,
or connects to a service. All configuration is requested by an explicit CLI command.
The memory hook adds nothing until the user turns it on with ``hermes aixy memory``.
"""

from .aixy_setup import handle_command, memory_hook, setup_parser


def register(ctx):
    """Expose the setup under ``hermes aixy`` and the opt-in team memory reminder."""
    ctx.register_cli_command(
        name="aixy",
        help="Connect Hermes to Aixy inference and optional MCP tools",
        setup_fn=setup_parser,
        handler_fn=handle_command,
    )
    ctx.register_hook("pre_llm_call", memory_hook(ctx.get_config))
