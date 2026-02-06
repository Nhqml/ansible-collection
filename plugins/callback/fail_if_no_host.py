import sys

from ansible import constants as C
from ansible.plugins.callback import CallbackBase

DOCUMENTATION = r"""
name: fail_if_no_host
type: aggregate
short_description: Fails with an error when no host was targeted
"""

class CallbackModule(CallbackBase):
    """
    This callback plugin displays an error and exits with non-zero code when no host is matched.

    This allows to effectively "fail" a playbook invocation when no host was targeted.
    """

    CALLBACK_VERSION = 2.0
    CALLBACK_TYPE = "aggregate"
    CALLBACK_NAME = "fail_if_no_host"

    def v2_playbook_on_no_hosts_matched(self):
        self._display.banner("NO HOST MATCHED", color=C.COLOR_ERROR)
        self._display.display(
            "This either mean you made a typo in the host part of your playbook, the limit argument or there are missing hosts from your inventory!",
            color=C.COLOR_HIGHLIGHT,
        )

        sys.exit(4)  # Same as ExitCode.HOST_UNREACHABLE
