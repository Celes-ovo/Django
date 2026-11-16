from rest_framework import serializers
from games.models import Game, GameCategory, Player, PlayerScore

from django.contrib.auth.models import User



class UserGameSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Game
        fields = (
            'url',
            'pk',
            'username',
            'games',
               )

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = (
            'url',
            'pk',
            'username',
            'games',
        )


class GameCategorySerializer(serializers.HyperlinkedModelSerializer):
    games = serializers.HyperlinkedRelatedField(
        many = True,
        read_only = True,
        view_name = 'game_detail'
    )

    class Meta:
        model = GameCategory
        fields = (
            'url',
            'pk',
            'name',
            'games',
        )


class GameSerializer(serializers.HyperlinkedModelSerializer):
    # 소유자 사용자 이름만 표시하려고 함(읽기 전용)
    owner = serializers.ReadOnlyField(source='owner.username')
    # id 대신 game category의 name을 보여주도록 함
    game_category = serializers.SlugRelatedField(
        queryset = GameCategory.objects.all(),
        slug_field = 'name'
    )
    
    class Meta:
        model = Game
        fields = (
            'url',
            'owner',
            'game_category',
            'name',
            'release_date',
            'played',
        )


# HyperLinkedModelSerializer : URL을 통해 관계를 나타내는 serializer
class ScoreSerializer(serializers.HyperlinkedModelSerializer):
    # game의 전체 detail을 보여주도록 함
    game = GameSerializer()
    
    # player : include하지 않음
    class Meta:
        model = PlayerScore
        fields = (
            'url',
            'pk',
            'score',
            'score_date',
            'game',
        )


class PlayerSerializer(serializers.HyperlinkedModelSerializer):
    scores = ScoreSerializer(many=True, read_only=True)
    gender = serializers.ChoiceField(
        choices = Player.GENDER_CHOICES
    )
    gender_description = serializers.CharField(
        source = 'get_gender_display',
        read_only = True
    )

    class Meta:
        model = Player
        fields = (
            'url',
            'name',
            'gender',
            'gender_description',
            'scores',
        )


# ModelSerializer : 모델의 필드를 자동으로 매핑
class PlayerScoreSerializer(serializers.ModelSerializer):
    player = serializers.SlugRelatedField(queryset = Player.objects.all(), slug_field = 'name')

    # id 대신 game의 name을 보여주도록 함
    game = serializers.SlugRelatedField(queryset = Game.objects.all(), slug_field = 'name')

    class Meta:
        model = PlayerScore
        fields = (
            'url',
            'pk',
            'score',
            'score_date',
            'player',
            'game',
        )