from django.conf import settings

def languages(request):
    return {
        'LANGUAGES': [
            ('fr', '🇫🇷 FR'),
            ('en', '🇬🇧 EN'),
            ('it', '🇮🇹 IT'),
        ]
    }
