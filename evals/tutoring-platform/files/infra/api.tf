resource "aws_ecs_service" "api" {
  name          = "aulas-api"
  desired_count = 2
}

resource "aws_ssm_parameter" "transcription_url" {
  name  = "/aulas/TRANSCRIPTION_URL"
  type  = "String"
  value = "https://transcribe.us-east-1.speech.example.com"
}

resource "aws_ssm_parameter" "moderation_url" {
  name  = "/aulas/MODERATION_URL"
  type  = "String"
  value = "https://moderation.sa-east-1.example.com"
}
