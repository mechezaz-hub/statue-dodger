def on_overlap_tile(sprite, location):
    global Score_Multiplier
    Score_Multiplier += 40
    tiles.set_tile_at(location, assets.tile("""
        transparency16
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile0
        """),
    on_overlap_tile)

def on_overlap_tile2(sprite2, location2):
    global Score_Multiplier
    Score_Multiplier += 20
    tiles.set_tile_at(location2, assets.tile("""
        transparency16
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile
        """),
    on_overlap_tile2)

def on_a_pressed():
    if mySprite.is_hitting_tile(CollisionDirection.BOTTOM):
        mySprite.vy = -200
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_overlap(sprite3, otherSprite):
    game.game_over(False)
sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap)

def on_on_score():
    game.game_over(True)
info.on_score(10000000000, on_on_score)

projectile: Sprite = None
Score_Multiplier = 0
mySprite: Sprite = None
tiles.set_tilemap(tilemap("""
    level1
    """))
mySprite = sprites.create(assets.image("""
    Princcess
    """), SpriteKind.player)
mySprite.vy = 500
controller.move_sprite(mySprite)
scene.camera_follow_sprite(mySprite)

def on_update_interval():
    global projectile
    projectile = sprites.create_projectile_from_side(assets.image("""
        Statue
        """), randint(-100, 180), 0)
    tiles.place_on_tile(projectile, tiles.get_tile_location(9, 5))
    info.change_score_by(Score_Multiplier)
game.on_update_interval(1, on_update_interval)
