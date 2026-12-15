# Support cases

Run `python3 -m unittest discover -s support-cases -v` from the repository root. Python 3.9+ is sufficient. These are local teaching examples with invented data. They make no network requests and require no account.

### 1. Why did the stock count go backwards?

The source sends revision 8 with four units. A delayed retry of revision 7 arrives later with six. Compare the source revision for the same item before applying an update. This example assumes the source assigns strictly increasing revisions per item.

**Reply to the counter** — “The older update arrived second. The example now keeps the four units from the latest revision. If your screen still shows six, please send the item reference and the time you refreshed.”

### 2. Why is a 60 km trip billed as 30 km?

The fictional agreement charges a $40 loading fee plus $2.25 per one-way kilometre. A 60 km round trip gives 30 billable kilometres. Round the mileage charge once, to cents.

**Reply to the customer** — “The truck travelled 60 km including the return. Your agreement bills only the outbound half. That's $67.50 for distance plus $40 for loading, for a total of $107.50 before tax.”

### 3. Did the report disappear?

Compare two stages using a local SQLite database. First look for a completed intake event. Then compare the selected workspace with the workspace in the test fixture. A successful intake and an empty filtered result can both be correct.

**Reply to the user** — “Please confirm which workspace you selected and the approximate upload time. I’ll check the intake log before asking you to upload again.”

**Supabase connection** — In a Supabase project I would separately verify the signed-in session, workspace membership and the query filters using authorized test accounts. This example models filtering only. It does not implement or test PostgreSQL Row Level Security.

