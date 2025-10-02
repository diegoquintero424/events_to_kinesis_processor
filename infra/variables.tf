variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "project_name" {
  type    = string
  default = "ev-firehose-demo"
}

variable "s3_bucket_name" {
  type        = string
  description = "Nombre del bucket S3 donde Firehose almacenará los objetos"
}