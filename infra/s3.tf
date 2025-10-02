resource "aws_s3_bucket" "data_lake" {
  bucket        = local.s3_bucket_name_local
  force_destroy = true

  tags = {
    Name        = "DemoEvent"
    Environment = "Dev"
  }
}