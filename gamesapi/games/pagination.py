from rest_framework.pagination import LimitOffsetPagination

class LimitOffsetPaginationWithMaxLimit(LimitOffsetPagination):
    max_limit = 10


REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS':
    'games.pagination.LimitOffsetPaginationWithMaxLimit',
    'page_size': 5
}