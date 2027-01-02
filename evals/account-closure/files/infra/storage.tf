resource "aws_s3_bucket" "analytics" {
  bucket = "example-analytics"
}

resource "aws_s3_bucket_lifecycle_configuration" "analytics" {
  bucket = aws_s3_bucket.analytics.id

  rule {
    id     = "expire-daily-snapshots"
    status = "Enabled"
    filter {
      prefix = "snapshot/"
    }
    expiration {
      days = 30
    }
  }

  rule {
    id     = "expire-query-results"
    status = "Enabled"
    filter {
      prefix = "query-results/"
    }
    expiration {
      days = 7
    }
  }
}

resource "aws_s3_bucket_lifecycle_configuration" "db_backups" {
  bucket = "example-db-backups"

  rule {
    id     = "expire-backups"
    status = "Enabled"
    filter {}
    expiration {
      days = 35
    }
  }
}
