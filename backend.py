import boto3

ddb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:8000",
    region_name="ap-south-1",
    aws_access_key_id="local",
    aws_secret_access_key="local",
)

table_name = "AnnadanaBatches"
if table_name not in [t.name for t in ddb.tables.all()]:
    table = ddb.create_table(
        TableName=table_name,
        KeySchema=[{"AttributeName": "batch_id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "batch_id", "AttributeType": "S"}],
        BillingMode="PAY_PER_REQUEST",
    )
    table.wait_until_exists()
else:
    table = ddb.Table(table_name)

table.put_item(
    Item={
        "batch_id": "DEMO-1",
        "zone": "Zone-02 (Avadi)",
        "meals": 35,
        "status": "OPEN",
    }
)
print("Stored:", table.get_item(Key={"batch_id": "DEMO-1"})["Item"])
