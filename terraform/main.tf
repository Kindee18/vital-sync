provider "aws" {
  region = "us-east-1"
}

resource "aws_vpc" "vital_vpc" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name = "vital-sync-vpc"
    Project = "Vital-Sync"
  }
}

resource "aws_subnet" "public_subnet" {
  vpc_id                  = aws_vpc.vital_vpc.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "us-east-1a"
  map_public_ip_on_launch = true

  tags = {
    Name = "vital-sync-public-subnet"
  }
}

resource "aws_security_group" "telehealth_sg" {
  name        = "telehealth-sg"
  description = "Allow traffic to telehealth services"
  vpc_id      = aws_vpc.vital_vpc.id

  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
