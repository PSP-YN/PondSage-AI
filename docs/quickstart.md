Introduction
AutoScientist quickstart
Edit on GitHub
Copy Markdown
Open in
Claude
Open in
ChatGPT
Open in
Cursor
Copy Markdown
View as Markdown
AutoScientist quickstart
Create a training-ready dataset, run AutoScientist, and download the best model checkpoint.
Try it in Google Colab
Follow the
AutoScientist API Colab notebook
for an interactive walkthrough.
This guide requires
adaption >= 0.7.0
. It uses
raw processing
for a short, standalone example. For best results, first improve your dataset with
Adaptive Data
, then pass that adapted dataset’s ID to AutoScientist. See the
AutoScientist overview
for how the research loop works and how to interpret its results.
Install the SDK
Section titled “Install the SDK”
Terminal window
pip
install
"adaption>=0.7.0"
Create an API key
Section titled “Create an API key”
Sign in
to Adaption.
Open
Settings
, then open
API
keys
.
Create a key and copy it. You will not be able to view the key again.
Store API keys in environment variables or a secret manager. Do not commit
them to source control.
Use the key in Python
Section titled “Use the key in Python”
For local testing, you can pass the key directly:
from
adaption
import
Adaption
client
=
Adaption(
api_key
=
"pt_live_..."
)
For applications and CI, set
ADAPTION_API_KEY
:
Terminal window
export
ADAPTION_API_KEY
=
"pt_live_..."
The SDK reads the environment variable automatically:
from
adaption
import
Adaption
client
=
Adaption()
Create a training-ready dataset
Section titled “Create a training-ready dataset”
Raw dataset creation
is appropriate only when a local file already contains prompt and completion columns. This example uses
training_data.csv
with
instruction
and
response
columns:
dataset
=
client.datasets.upload_file(
"training_data.csv"
,
processing_mode
=
"raw"
,
column_mapping
=
{
"prompt"
:
"instruction"
,
"completion"
:
"response"
,
},
)
dataset_id
=
dataset.dataset_id
print
(dataset_id)
The upload is processed asynchronously after it is completed. Poll the
dataset status
until the row count is available before using the dataset:
import
time
while
True
:
status
=
client.datasets.get_status(dataset_id)
if
status.status
==
"failed"
:
err
=
status.error_data
msg
=
(err
and
err.message)
or
"unknown error"
raise
RuntimeError
(
f
"Ingestion failed:
{
msg
}
"
)
if
status.row_count
is
not
None
:
print
(
f
"Imported
{
status.row_count
}
rows"
)
break
time.sleep(
5
)
Augment the dataset with additional rows
Section titled “Augment the dataset with additional rows”
Augmentation
is optional but strongly recommended. Many of our models require a minimum dataset size to guarantee reasonable performance. See
supported models
for specific requirements.
This example targets at least 20,000 domain rows, then adds enough general-purpose rows for them to make up 40% of the augmented dataset.
Why add general-purpose rows?
Fine-tuning on domain-specific data alone
can cause
catastrophic forgetting
; the model loses general capabilities it
learned during pre-training. Mixing in general-purpose data preserves these
existing strengths while the model learns your domain, leading to a more
robust and well-rounded fine-tune.
import
math
dataset
=
client.datasets.get(
dataset_id
=
dataset_id)
domain_rows_to_add
=
max
(
0
,
20_000
-
(dataset.row_count
or
0
))
total_domain_rows
=
(dataset.row_count
or
0
)
+
domain_rows_to_add
target_general_ratio
=
0.4
general_rows_to_add
=
math.ceil(
target_general_ratio
*
total_domain_rows
/
(
1
-
target_general_ratio)
)
print
(
f
"Domain rows to add:
{
domain_rows_to_add
}
"
)
print
(
f
"General rows to add:
{
general_rows_to_add
}
"
)
Run AutoScientist
Section titled “Run AutoScientist”
Create an
AutoScientist run
from the prepared dataset:
run
=
client.autoscientist.create(
dataset_id
=
dataset_id,
augmentation_domain_rows
=
domain_rows_to_add,
augmentation_general_rows
=
general_rows_to_add,
)
print
(run.id, run.status)
# "pending"
To specify a model for your run, pass the
model
parameter to
client.autoscientist.create()
. If omitted, AutoScientist automatically selects the best model for your dataset. For comprehensive details on context limits, training types (LoRA vs. Full), and multimodal capabilities, see the
Supported models
documentation.
Wait for the run to complete
Section titled “Wait for the run to complete”
Wait for the run, then inspect its
status and results
:
run
=
client.autoscientist.wait_for_completion(run.id)
if
run.status
!=
"succeeded"
:
raise
RuntimeError
(
f
"
{
run.status
}
:
{
run.error
}
"
)
print
(
f
"Best win rate:
{
run.best_win_rate
}
"
)
Download the model
Section titled “Download the model”
download_available
confirms that AutoScientist produced a checkpoint. The
download endpoint
streams the archive without loading it into memory:
if
not
run.download_available:
raise
RuntimeError
(
"The checkpoint is not available for download"
)
with
client.autoscientist.with_streaming_response.download(run.id)
as
response:
response.stream_to_file(
"best-checkpoint.tgz"
)
The archive contains the checkpoint from the best iteration, not necessarily the last iteration. See the
create
reference
for all run parameters and the
get
reference
for response fields.