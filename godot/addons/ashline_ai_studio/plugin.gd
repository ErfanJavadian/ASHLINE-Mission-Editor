@tool
extends EditorPlugin

const DOCK_TITLE := "ASHLINE AI STUDIO"

var _dock: VBoxContainer
var _status: Label
var _project_info: RichTextLabel


func _enter_tree() -> void:
	_build_dock()
	add_control_to_dock(DOCK_SLOT_RIGHT_UL, _dock)
	_refresh_project_overview()


func _exit_tree() -> void:
	if is_instance_valid(_dock):
		remove_control_from_docks(_dock)
		_dock.queue_free()


func _build_dock() -> void:
	_dock = VBoxContainer.new()
	_dock.name = "AshlineAIStudioDock"
	_dock.custom_minimum_size = Vector2(280, 220)

	var heading := Label.new()
	heading.text = DOCK_TITLE
	heading.add_theme_font_size_override("font_size", 18)
	_dock.add_child(heading)

	_status = Label.new()
	_status.text = "Foundation plugin loaded · read-only mode"
	_status.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_dock.add_child(_status)

	var refresh_button := Button.new()
	refresh_button.text = "Refresh project overview"
	refresh_button.pressed.connect(_refresh_project_overview)
	_dock.add_child(refresh_button)

	_project_info = RichTextLabel.new()
	_project_info.bbcode_enabled = true
	_project_info.fit_content = true
	_project_info.scroll_active = true
	_project_info.size_flags_vertical = Control.SIZE_EXPAND_FILL
	_dock.add_child(_project_info)


func _refresh_project_overview() -> void:
	if not is_instance_valid(_project_info):
		return
	var root := ProjectSettings.globalize_path("res://")
	var directories := DirAccess.get_directories_at("res://")
	var files := DirAccess.get_files_at("res://")
	_project_info.clear()
	_project_info.append_text("[b]Project root[/b]\n%s\n\n" % root)
	_project_info.append_text("[b]Top-level folders (%d)[/b]\n" % directories.size())
	for directory in directories:
		_project_info.append_text("• %s\n" % directory)
	_project_info.append_text("\n[b]Top-level files (%d)[/b]\n" % files.size())
	for file_name in files:
		_project_info.append_text("• %s\n" % file_name)
	_status.text = "Project overview refreshed · no files changed"
