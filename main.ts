scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile0
        `, function on_overlap_tile(sprite: Sprite, location: tiles.Location) {
    
    Score_Multiplier += 40
    tiles.setTileAt(location, assets.tile`
        transparency16
        `)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`
        myTile
        `, function on_overlap_tile2(sprite2: Sprite, location2: tiles.Location) {
    
    Score_Multiplier += 20
    tiles.setTileAt(location2, assets.tile`
        transparency16
        `)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function on_a_pressed() {
    if (mySprite.isHittingTile(CollisionDirection.Bottom)) {
        mySprite.vy = -200
    }
    
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Projectile, function on_on_overlap(sprite3: Sprite, otherSprite: Sprite) {
    game.gameOver(false)
})
info.onScore(10000000000, function on_on_score() {
    game.gameOver(true)
})
let projectile : Sprite = null
let Score_Multiplier = 0
let mySprite : Sprite = null
tiles.setTilemap(tilemap`
    level1
    `)
mySprite = sprites.create(assets.image`
    Princcess
    `, SpriteKind.Player)
mySprite.vy = 500
controller.moveSprite(mySprite)
scene.cameraFollowSprite(mySprite)
game.onUpdateInterval(1, function on_update_interval() {
    
    projectile = sprites.createProjectileFromSide(assets.image`
        Statue
        `, randint(-100, 180), 0)
    tiles.placeOnTile(projectile, tiles.getTileLocation(9, 5))
    info.changeScoreBy(Score_Multiplier)
})
