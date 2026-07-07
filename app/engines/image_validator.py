def validate_image_health(image_url: str):
    """
    Simulates AI image analysis for crop health.
    In a real system, this would call a Vision model (CNN/ViT).
    """
    if not image_url:
        return "missing"

    # For demo, we assume most images are valid
    return "used"
