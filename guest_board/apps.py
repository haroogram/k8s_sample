from django.apps import AppConfig


class GuestBoardConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'guest_board'
    verbose_name = '비회원 게시판'
