variable "instance_type" {
  description = "EC2 intance type"
  type        = string
  default     = "t3.micro"
}

variable "key_name" {
  description = "Existing EC2 key pair name to enable SSH access"
  type        = string
}

variable "my_ip" {
  description = "Your public IPv4 address in CIDR format"
  type        = string
}