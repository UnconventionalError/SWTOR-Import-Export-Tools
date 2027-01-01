"""Viewport file handlers and the options dialog shared by the four importers."""
import os
import bpy


def viewport_drop(context):
    # leave drops in other editors and mesh edit mode alone
    return bool(context.area and context.area.type == 'VIEW_3D' and context.mode == 'OBJECT')


# each file type points back to the same importer we use in file > import
# so we only have one set of options to keep up to date
class SWTOR_FH_gr2(bpy.types.FileHandler):
    bl_idname = "SWTOR_FH_gr2"
    bl_label = "SWTOR Objects and Skeletons"
    bl_import_operator = "import_mesh.gr2"
    bl_file_extensions = ".gr2"

    @classmethod
    def poll_drop(cls, context):
        return viewport_drop(context)


class SWTOR_FH_clo(bpy.types.FileHandler):
    bl_idname = "SWTOR_FH_clo"
    bl_label = "SWTOR Cloth Physics"
    bl_import_operator = "import_cloth.clo"
    bl_file_extensions = ".clo"

    @classmethod
    def poll_drop(cls, context):
        return viewport_drop(context)


class SWTOR_FH_fxspec(bpy.types.FileHandler):
    bl_idname = "SWTOR_FH_fxspec"
    bl_label = "SWTOR FX Spec"
    bl_import_operator = "import_scene.swtor_fxspec"
    bl_file_extensions = ".fxspec"

    @classmethod
    def poll_drop(cls, context):
        return viewport_drop(context)


class SWTOR_FH_jba(bpy.types.FileHandler):
    bl_idname = "SWTOR_FH_jba"
    bl_label = "SWTOR Animation"
    bl_import_operator = "import_animation.jba"
    bl_file_extensions = ".jba"

    @classmethod
    def poll_drop(cls, context):
        return viewport_drop(context)


HANDLERS = (SWTOR_FH_gr2, SWTOR_FH_clo, SWTOR_FH_fxspec, SWTOR_FH_jba)


def is_drop(operator, event):
    # blender supplies the folder and filenames together. a single file may
    # also arrive as just a filepath. don't mistake the last folder for a drop.
    # skip_save on each importer keeps the previous file list from
    # opening this popup again when we go back to file > import
    if operator.files and operator.directory:
        return True
    return (getattr(event, 'type', None) == 'DROP'
            and operator.filepath.lower().endswith(operator.filename_ext))


def show_options(operator, context):
    # one confirmation for the whole selection. blender calls execute only
    # after import is pressed, so cancelling doesn't need any scene cleanup
    count = len(operator.files)
    if count > 1:
        title = f"Import {count} {operator.filename_ext[1:].upper()} files"
    else:
        name = operator.files[0].name if count else os.path.basename(operator.filepath)
        title = f"Import {name}"
    return context.window_manager.invoke_props_dialog(
        operator, width=470, title=title, confirm_text="Import", translate=False)


def option_group(layout, context, identifier, default_closed):
    # the file browser supports collapsible panels. use ordinary boxes in
    # dialogs so the same properties work without relying on a panel region
    if context.area and context.area.type == 'FILE_BROWSER':
        return layout.panel(identifier, default_closed=default_closed)
    box = layout.box()
    return box.row(), box.column(align=True)
