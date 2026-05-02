import schemathesis
import pytest

# 1. Load the schema
schema = schemathesis.openapi.from_url("https://qa-cci.smartcmobile.net/BillingAPI/swagger/v1/swagger.json")

# 2. Filter the schema FIRST to only include your specific POST endpoint
# Replace "/submit-data" with your actual path from Swagger
targeted_schema = schema.include(path="/submit-data", method="POST")

# 3. Use the filtered schema with NO arguments in parametrize
@targeted_schema.parametrize()
def test_api_fuzzing(case):
    response = case.call()
    case.validate_response(response)