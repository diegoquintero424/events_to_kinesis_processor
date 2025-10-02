locals {
  account_id           = data.aws_caller_identity.current.account_id
  s3_bucket_name_local = "${var.s3_bucket_name}-${data.aws_caller_identity.current.account_id}"
}
 