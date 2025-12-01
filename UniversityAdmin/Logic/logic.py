# -*- coding: utf-8 -*-

def SetDefaultImage(obj):
    """Set default image for objects that don't have one"""
    if hasattr(obj, 'image_url') and not obj.image_url:
        obj.image_url = '/static/images/default.jpg'
    return obj

def FormatDateTime(dt):
    """Format datetime objects"""
    if dt:
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    return None
