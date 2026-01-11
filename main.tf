terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "3.5.0"
    }
  }
}

provider "google" {
  project = "infinity-x-one-systems"
  region  = "us-central1"
}

resource "google_project_service" "run" {
  service = "run.googleapis.com"
}

resource "google_cloud_run_v2_service" "control_plane" {
  name     = "control-plane"
  location = "us-central1"

  template {
    containers {
      image = "gcr.io/infinity-x-one-systems/control-plane"
    }
  }
}
