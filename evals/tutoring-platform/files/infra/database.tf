resource "aws_db_instance" "main" {
  identifier              = "aulas"
  engine                  = "postgres"
  storage_encrypted       = true
  publicly_accessible     = false
  backup_retention_period = 14
}
