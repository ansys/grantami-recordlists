"""Delete every record list visible to one Granta MI user.

Reads TEST_SL_URL, TEST_USER and TEST_PASS from the environment. Lists the user
cannot delete are skipped with a warning.
"""

import os

from ansys.openapi.common import ApiException

from ansys.grantami.recordlists import Connection

client = (
    Connection(os.environ["TEST_SL_URL"])
    .with_credentials(os.environ["TEST_USER"], os.environ["TEST_PASS"])
    .connect()
)

for record_list in client.get_all_lists():
    try:
        if record_list.published:
            if not record_list.awaiting_approval:
                record_list = client.request_list_approval(record_list)
            record_list = client.unpublish_list(record_list)
        client.delete_list(record_list)
        print(f"Deleted {record_list.name!r}")
    except ApiException as e:
        print(f"::warning::Could not delete {record_list.name!r}: HTTP {e.status_code}")
