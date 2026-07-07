# Crop Lifecycle Data for Meri Fasal AI

CROP_LIFECYCLES = {
    "wheat": {
        "phases": [
            {"name": "Germination / Crown Root Initiation", "start_day": 0, "end_day": 25},
            {"name": "Tillering", "start_day": 26, "end_day": 50},
            {"name": "Jointing / Stem Elongation", "start_day": 51, "end_day": 85},
            {"name": "Heading / Flowering", "start_day": 86, "end_day": 105},
            {"name": "Grain Filling / Maturation", "start_day": 106, "end_day": 130}
        ],
        "mandi_active_from": 120
    },
    "rice": {
        "phases": [
            {"name": "Seedling / Nursery", "start_day": 0, "end_day": 25},
            {"name": "Transplanting / Tillering", "start_day": 26, "end_day": 60},
            {"name": "Panicle Initiation", "start_day": 61, "end_day": 90},
            {"name": "Heading / Flowering", "start_day": 91, "end_day": 110},
            {"name": "Grain Filling / Ripening", "start_day": 111, "end_day": 140}
        ],
        "mandi_active_from": 130
    },
    "maize": {
        "phases": [
            {"name": "Seedling", "start_day": 0, "end_day": 20},
            {"name": "Vegetative Growth", "start_day": 21, "end_day": 55},
            {"name": "Tasseling / Silking", "start_day": 56, "end_day": 80},
            {"name": "Ear Formation / Blister", "start_day": 81, "end_day": 100},
            {"name": "Dough / Dent Stage", "start_day": 101, "end_day": 120}
        ],
        "mandi_active_from": 110
    }
}
