# Bus personalizado
resource "aws_cloudwatch_event_bus" "custom_bus" {
  name = "${var.project_name}-custom-bus"
}

resource "aws_cloudwatch_event_rule" "test_rule" {
  name           = "${var.project_name}-rule"
  description    = "Rule to forward test events to Firehose"
  event_bus_name = aws_cloudwatch_event_bus.custom_bus.name


  event_pattern = jsonencode({
    "source" : ["ev.demo"],
    "detail-type" : ["test-event"]
  })
}

resource "aws_cloudwatch_event_target" "to_firehose" {
  rule           = aws_cloudwatch_event_rule.test_rule.name
  arn            = aws_kinesis_firehose_delivery_stream.delivery.arn
  role_arn       = aws_iam_role.eventbridge_put_firehose_role.arn
  event_bus_name = aws_cloudwatch_event_bus.custom_bus.name
}
