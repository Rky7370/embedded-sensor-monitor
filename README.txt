EMBEDDED SYSTEMS INTERNSHIP – DEFINE INTERFACES Simulated Sensor Monitor

FILES - practice-data.csv: supplied synthetic sample readings (24
rows) - data-dictionary.csv: field definitions supplied for the task -
interface-specification.docx: input/output interface contract and
assumptions - validate_sensor_data.py: reproducible local CSV
validator - validation-evidence.csv: test cases and observed outcomes

HOW TO RUN 1. Install Python 3. 2. Keep all files in one folder. 3. Run:
python validate_sensor_data.py practice-data.csv 4. Expected baseline
output: PASS: 24 rows; all interface checks passed

INTERFACE SUMMARY Input: six-column CSV (sample_id, timestamp, sensor,
value, threshold, status). Output: PASS/FAIL text plus process exit code
(0=PASS, 1=FAIL). Allowed sensors: voltage, current, temperature.
Allowed statuses: open, pending, closed.

ASSUMPTIONS The dictionary did not specify units. For this practice
project, units are assumed to be V, A, and °C for voltage, current, and
temperature respectively. value and threshold use the same unit for each
sensor. This assumption must be confirmed before real-world use. status
is only validated and passed through; no meaning or relation to
threshold is assumed.

LIMITATIONS All data is synthetic. This is a software
interface-validation exercise only. It does not read hardware sensors,
control equipment, or connect to any production system. Validation
evidence includes the baseline dataset and negative test scenarios;
negative cases are described as controlled test mutations and are not
edits to the supplied source CSV.

WORKFLOW Supplied CSV + data dictionary -> interface rules -> local
validator -> validation evidence -> report. The original supplied CSV is
retained unchanged.
