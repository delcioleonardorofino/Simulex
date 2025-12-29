def update_object(obj, data):
    
    for key, value in data.dict().items():
        setattr(obj, key, value)
    return obj