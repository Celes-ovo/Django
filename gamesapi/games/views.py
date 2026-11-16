from django.shortcuts import render
from rest_framework import permissions
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from games.permissions import IsOwnerOrReadOnly

# Create your views here.
from django.http import HttpResponse
from django.contrib.auth.models import User
from games.serializers import UserSerializer
# from django.views.decorators.csrf import csrf_exempt

from rest_framework.renderers import JSONRenderer
from rest_framework.parsers import JSONParser
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from games.models import GameCategory, Game, Player, PlayerScore
from games.serializers import GameSerializer, GameCategorySerializer, PlayerSerializer, PlayerScoreSerializer

from rest_framework import generics
from rest_framework.response import Response
from rest_framework.reverse import reverse

from rest_framework.throttling import ScopedRateThrottle

# from rest_framework import filters
from django_filters import rest_framework as filters
from django_filters import NumberFilter, DateTimeFilter, AllValuesFilter


# User
class UserList(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    name = 'user-list'

class UserDetail(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    name = 'user-detail'



# Game Category
class GameCategoryList(generics.ListCreateAPIView):
    queryset = GameCategory.objects.all()
    serializer_class = GameCategorySerializer
    name = 'gamecategory-list'
    throttle_scope = 'game-categories'
    throttle_classes = (ScopedRateThrottle,)
    #
    filter_fields = ('name',)
    search_fields = ('^name',)
    ordering_fields = ('name',)


class GameCategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = GameCategory.objects.all()
    serializer_class = GameCategorySerializer
    name = 'gamecategory-detail'
    throttle_scope = 'game-categories'
    throttle_classes = (ScopedRateThrottle,)


# Games
class GameList(generics.ListCreateAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    name = 'game-list'
    permission_classes = (
        IsAuthenticatedOrReadOnly,
        IsOwnerOrReadOnly
    )
    
    filter_fields = ('name', 'category', 'release_date',
                     'played', 'owner')
    search_fields = ('^name',)
    ordering_fields = ('name', 'release_date')
    
    def perform_create(self, serializer):
        # 요청으로 받은 사용자로 소유자를 설정하기 위해
        # create method에게 추가적인 owner field를 전달한다.
        serializer.save(owner=self.request.user)


class GameDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Game.objects.all()
    serializer_class = GameSerializer
    name = 'game-detail'
    permission_classes = (
        IsAuthenticatedOrReadOnly,
        IsOwnerOrReadOnly
    )


# Player
class PlayerList(generics.ListCreateAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer
    name = 'player-list'

class PlayerDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer
    name = 'player-detail'


#
class PlayerScoreFilter(filters.FilterSet):
    min_score = NumberFilter(field_name='score', lookup_expr='gte')
    max_score = NumberFilter(field_name='score', lookup_expr='lte')
    from_score_date = DateTimeFilter(field_name='score_date', lookup_expr='gte')
    to_score_date = DateTimeFilter(field_name='score_date', lookup_expr='lte')

    player_name = AllValuesFilter(field_name='player__name')
    game_name = AllValuesFilter(field_name='game__name')

    class Meta:
        model = PlayerScore
        fields = ('score', 'from_score_date', 'to_score_date', 
                  'min_score', 'max_score', 'player_name', 'game_name')


# Player score
class PlayerScoreList(generics.ListCreateAPIView):
    queryset = PlayerScore.objects.all()
    serializer_class = PlayerScoreSerializer
    name = 'playerscore-list'
    filter_class = PlayerScoreFilter
    ordering_fields = ('score', 'score_date')


class PlayerScoreDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = PlayerScore.objects.all()
    serializer_class = PlayerScoreSerializer
    name = 'playerscore-detail'


# ApiRoot class 선언
class ApiRoot(generics.GenericAPIView):
    name = 'api-root'

    def get(self, request, *args, **kwargs):
        return Response(
            {
                'players' : reverse(PlayerList.name, request=request),
                'game-categories' : reverse(GameCategoryList.name, request=request),
                'games' : reverse(GameList.name, request=request),
                'player-scores' : reverse(PlayerScoreList.name, request=request),
                'users' : reverse(UserList.name, request=request),
            }
        )