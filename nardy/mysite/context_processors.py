from .menu import MENU_DICT

def menu(request):
    return {'menu_items': MENU_DICT}