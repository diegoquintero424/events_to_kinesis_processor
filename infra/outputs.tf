output "s3_bucket" {
  value = aws_s3_bucket.data_lake.id
}

output "firehose_name" {
  value = aws_kinesis_firehose_delivery_stream.delivery.name
}

output "eventbridge_rule" {
  value = aws_cloudwatch_event_rule.test_rule.name
}

output "custom_bus" {
  value = aws_cloudwatch_event_bus.custom_bus.name
}
