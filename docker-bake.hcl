# Builds the three images at once, on any system: docker buildx bake
group "default" {
  targets = ["image"]
}

target "image" {
  name       = "python-ds-${variant}"
  matrix     = { variant = ["small", "normal", "large"] }
  dockerfile = "docker/Dockerfile"
  args       = { VARIANT = variant }
  tags       = ["python-ds:${variant}"]
}
