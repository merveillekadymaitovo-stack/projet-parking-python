import pytest
from model.camera import Camera

def test_camera_capture():
    cam = Camera("CAM1")
    voiture = cam.capturer_infos_vehicule()
    assert voiture.immatriculation is not None
