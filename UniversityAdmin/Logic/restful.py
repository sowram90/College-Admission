# -*- coding: utf-8 -*-

# Item constants for REST API
ITEM_ID = 'id'
ITEM_USERNAME = 'username'
ITEM_PASSWORD = 'password'
ITEM_TELEPHONE = 'telephone'
ITEM_NAME = 'name'
ITEM_CHECKCODE = 'checkcode'
ITEM_FLAG_TELEPHONE = 'flag_telephone'
ITEM_DTCREATE = 'dtcreate'
ITEM_SOURCE = 'source'
ITEM_CODE = 'code'
ITEM_OS = 'os'
ITEM_OBJECTS = 'objects'
ITEM_IMAGE = 'image_url'

def PostAccount(data):
    """Process account creation"""
    return {
        ITEM_ID: 0,
        ITEM_USERNAME: data.get(ITEM_USERNAME),
        ITEM_TELEPHONE: data.get(ITEM_TELEPHONE),
        ITEM_DTCREATE: None
    }
