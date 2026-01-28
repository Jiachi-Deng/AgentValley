extends CharacterBody2D

const SPEED := 150.0

@onready var sprite: Sprite2D = $Sprite2D
@onready var animation_player: AnimationPlayer = $AnimationPlayer

var last_direction := Vector2.DOWN

func _physics_process(_delta: float) -> void:
	var input_direction := Vector2.ZERO
	input_direction.x = Input.get_axis("ui_left", "ui_right")
	input_direction.y = Input.get_axis("ui_up", "ui_down")
	
	if input_direction != Vector2.ZERO:
		input_direction = input_direction.normalized()
		last_direction = input_direction
		velocity = input_direction * SPEED
		_update_animation(input_direction, true)
	else:
		velocity = Vector2.ZERO
		_update_animation(last_direction, false)
	
	move_and_slide()

func _update_animation(direction: Vector2, is_moving: bool) -> void:
	var anim_direction := "down"
	
	if abs(direction.x) > abs(direction.y):
		if direction.x > 0:
			anim_direction = "right"
		else:
			anim_direction = "left"
	else:
		if direction.y > 0:
			anim_direction = "down"
		else:
			anim_direction = "up"
	
	if is_moving:
		animation_player.play("walk_" + anim_direction)
	else:
		animation_player.play("idle_" + anim_direction)

func _update_sprite_frame(direction: Vector2) -> void:
	if abs(direction.x) > abs(direction.y):
		if direction.x > 0:
			sprite.frame = 8
		else:
			sprite.frame = 4
	else:
		if direction.y > 0:
			sprite.frame = 0
		else:
			sprite.frame = 12
