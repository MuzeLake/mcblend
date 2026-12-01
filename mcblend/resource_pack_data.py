# type: ignore
'''
Custom Blender objects with properties of the resource pack.
'''
from typing import cast

from bpy.types import PropertyGroup
from bpy.props import (
    CollectionProperty, EnumProperty, IntProperty, StringProperty)

from .common_data import MCBLEND_DbEntry
from .operator_func.db_handler import get_db_handler

# RENDER CONTROLLER'S MATERIAL FIELD FOR ENTITY SELECTION
def enum_entity_materials(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the materials enum property of the
    MCBLEND_EntityMaterialPattern.
    '''
    return get_db_handler().gui_enum_entity_materials(
        self.active_rc_pk, self.active_entity_pk, self.pattern)


class MCBLEND_EntityMaterialPattern(PropertyGroup):
    '''
    Used to store information about material field in a render controller of
    the selected entity in the GUI of the model importer.
    '''
    # Reused properties from parent objects for quick access
    active_rc_pk: IntProperty(
        description=(
            "拥有该材质模式的渲染控制器的主键")
    )
    active_entity_pk: IntProperty(
        description="活动实体的主键")

    # Actual properties of the object
    pattern: StringProperty(
        description="该材质模式的 pattern 值")
    materials: EnumProperty(
        items=enum_entity_materials,
        description="该材质模式的 material 值")

# RENDER CONTROLLER FOR ENTITY SELECTION
def enum_entity_geometries(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the geometries enum property of the
    MCBLEND_EntityRenderController.
    '''
    # pylint: disable=unused-argument
    entity_pk = self.active_entity_pk
    if self.primary_key != -1:
        return get_db_handler().gui_enum_entity_geometries(
            self.primary_key, entity_pk)
    return get_db_handler().gui_enum_entity_geometries_for_fake_rc(
        entity_pk)

def enum_entity_textures(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the textues enum property of the
    MCBLEND_EntityRenderController.
    '''
    # pylint: disable=unused-argument
    entity_pk = self.active_entity_pk
    if self.primary_key != -1:
        return get_db_handler().gui_enum_entity_textures(
                self.primary_key, entity_pk)
    return get_db_handler().gui_enum_entity_textures_for_fake_rc(
        entity_pk)

def enum_fake_entity_material_patterns(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the fake_material_patterns enum property of the
    MCBLEND_EntityRenderController.

    Fake marerial patterns are used only when the render controller is not
    found. It lists all of the materials defined in the entity.
    '''
    # pylint: disable=unused-argument
    return get_db_handler().gui_enum_entity_fake_material_patterns(
        self.active_entity_pk)


class MCBLEND_EntityRenderController(PropertyGroup):
    '''
    Used to store infromation about one of the render controllers of the
    selected entity in the GUI of the model impoerter.
    '''
    # Reused properties from parent objects for quick access
    active_entity_pk: IntProperty(
        description="所选实体的主键")

    # Actual properties of the object
    primary_key: IntProperty(
        description="该渲染控制器的主键")
    identifier: StringProperty(
        description="该渲染控制器的标识符")

    geometries: EnumProperty(
        items=enum_entity_geometries,
        description="该渲染控制器的几何体列表")
        # update=update_geometries)
    textures: EnumProperty(
        items=enum_entity_textures,
        description="该渲染控制器的贴图列表")

    # Material pattern is a star pattern that matches the names of the bones
    # in the geometry to assign materials
    material_patterns: CollectionProperty(
        type=MCBLEND_EntityMaterialPattern,
        description="该渲染控制器使用的材质模式列表")
    fake_material_patterns: EnumProperty(
        description=(
            "当该渲染控制器是假渲染控制器（即不在数据库中）时，"
            "可以使用的材质列表。它会应用到 '*' 模式。"),
        items=enum_fake_entity_material_patterns)

# RENDER CONTROLLER'S MATERIAL FIELD FOR ATTACHABLE SELECTION
def enum_attachable_materials(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the materials enum property of the
    MCBLEND_AttachableMaterialPattern.
    '''
    return get_db_handler().gui_enum_attachable_materials(
        self.active_rc_pk, self.active_attachable_pk, self.pattern)


class MCBLEND_AttachableMaterialPattern(PropertyGroup):
    '''
    Used to store information about material field in a render controller of
    the selected attachable in the GUI of the model importer.
    '''
    # Reused properties from parent objects for quick access
    active_rc_pk: IntProperty(
        description=(
            "拥有该材质模式的渲染控制器的主键")
    )
    active_attachable_pk: IntProperty(
        description="活动附件的主键")

    # Actual properties of the object
    pattern: StringProperty(
        description="该材质模式的 pattern 值")
    materials: EnumProperty(
        items=enum_attachable_materials,
        description="该材质模式的 material 值")

# RENDER CONTROLLER FOR ATTACHABLE SELECTION
def enum_attachable_geometries(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the geometries enum property of the
    MCBLEND_AttachableRenderController.
    '''
    # pylint: disable=unused-argument
    attachable_pk = self.active_attachable_pk
    if self.primary_key != -1:
        return get_db_handler().gui_enum_attachable_geometries(
            self.primary_key, attachable_pk)
    return get_db_handler().gui_enum_attachable_geometries_for_fake_rc(
        attachable_pk)

def enum_attachable_textures(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the textues enum property of the
    MCBLEND_AttachableRenderController.
    '''
    # pylint: disable=unused-argument
    attachable_pk = self.active_attachable_pk
    if self.primary_key != -1:
        return get_db_handler().gui_enum_attachable_textures(
                self.primary_key, attachable_pk)
    return get_db_handler().gui_enum_attachable_textures_for_fake_rc(
        attachable_pk)

def enum_fake_attachable_material_patterns(self, context) -> list[tuple[str, str, str]]:
    '''
    Generates list for the fake_material_patterns enum property of the
    MCBLEND_AttachableRenderController.

    Fake marerial patterns are used only when the render controller is not
    found. It lists all of the materials defined in the attachable.
    '''
    # pylint: disable=unused-argument
    return get_db_handler().gui_enum_attachable_fake_material_patterns(
        self.active_attachable_pk)


class MCBLEND_AttachableRenderController(PropertyGroup):
    '''
    Used to store infromation about one of the render controllers of the
    selected attachable in the GUI of the model impoerter.
    '''
    # Reused properties from parent objects for quick access
    active_attachable_pk: IntProperty(
        description="所选附件的主键")

    # Actual properties of the object
    primary_key: IntProperty(
        description="该渲染控制器的主键")
    identifier: StringProperty(
        description="该渲染控制器的标识符")

    geometries: EnumProperty(
        items=enum_attachable_geometries,
        description="该渲染控制器的几何体列表")
        # update=update_geometries)
    textures: EnumProperty(
        items=enum_attachable_textures,
        description="该渲染控制器的贴图列表")

    # Material pattern is a star pattern that matches the names of the bones
    # in the geometry to assign materials
    material_patterns: CollectionProperty(
        type=MCBLEND_AttachableMaterialPattern,
        description="该渲染控制器使用的材质模式列表")
    fake_material_patterns: EnumProperty(
        description=(
            "当该渲染控制器是假渲染控制器（即不在数据库中）时，"
            "可以使用的材质列表。它会应用到 '*' 模式。"),
        items=enum_fake_attachable_material_patterns)

# RESOURCE PACK (PROJECT)
def update_selected_entity(self, context) -> None:
    '''
    Called on update of selected_entity property of the
    MCBLEND_ProjectProperties. Loads the data related to the selected entity
    from the database and assigns it to self.entities and
    self.render_Controllers.
    '''
    # pylint: disable=unused-argument
    self = cast(MCBLEND_ProjectProperties, self)
    # The update callback is also called when the property is reset (e.g.
    # when resource packs are loaded/unloaded). In that case the selected
    # entity may not exist (or may be an empty string).
    selected_entity = self.selected_entity
    if selected_entity not in self.entities:
        self.entity_render_controllers.clear()
        return
    pk = self.entities[selected_entity].primary_key
    self.entity_render_controllers.clear()
    db_handler = get_db_handler()
    for rc_pk, rc_identifier in db_handler.list_entity_render_controllers(pk):
        rc = self.entity_render_controllers.add()
        rc.primary_key = -1 if rc_pk is None else rc_pk
        rc.identifier = rc_identifier
        rc.active_entity_pk = pk
        for pattern in db_handler.list_bone_name_patterns(rc_pk):
            pattern_field = rc.material_patterns.add()
            pattern_field.pattern = pattern
            # Reused properties
            pattern_field.active_entity_pk = pk
            pattern_field.active_rc_pk = rc_pk

def update_selected_attachable(self, context) -> None:
    '''
    Called on update of selected_attachable property of the
    MCBLEND_ProjectProperties. Loads the data related to the selected
    attachable from the database and assigns it to self.attachables and
    self.render_Controllers.
    '''
    # pylint: disable=unused-argument
    self = cast(MCBLEND_ProjectProperties, self)
    # The update callback is also called when the property is reset (e.g.
    # when resource packs are loaded/unloaded). In that case the selected
    # attachable may not exist (or may be an empty string).
    selected_attachable = self.selected_attachable
    if selected_attachable not in self.attachables:
        self.attachable_render_controllers.clear()
        return
    pk = self.attachables[selected_attachable].primary_key
    self.attachable_render_controllers.clear()
    db_handler = get_db_handler()
    for rc_pk, rc_identifier in db_handler.list_attachable_render_controllers(pk):
        rc = self.attachable_render_controllers.add()
        rc.primary_key = -1 if rc_pk is None else rc_pk
        rc.identifier = rc_identifier
        rc.active_attachable_pk = pk
        for pattern in db_handler.list_bone_name_patterns(rc_pk):
            pattern_field = rc.material_patterns.add()
            pattern_field.pattern = pattern
            # Reused properties
            pattern_field.active_attachable_pk = pk
            pattern_field.active_rc_pk = rc_pk


class MCBLEND_ProjectProperties(PropertyGroup):
    '''
    Used to store information about the resource pack for the GUI of the model
    importer.
    '''
    importer_type: EnumProperty(
        items=[
            (
                "ENTITY",
                "从实体导入",
                "导入资源包中所选实体的模型"
            ),
            (
                "ATTACHABLE",
                "从附件导入",
                "导入资源包中所选附件的模型"
            )
        ],
        name="导入器类型",
        description="模型导入器的类型"
    )
    selected_entity: StringProperty(
        default="",
        description="要加载的实体名称",
        update=update_selected_entity)
    entities: CollectionProperty(
        type=MCBLEND_DbEntry,
        description="已加载的实体列表")
    entity_render_controllers: CollectionProperty(
        type=MCBLEND_EntityRenderController,
        description="该实体的渲染控制器列表")

    selected_attachable: StringProperty(
        default="",
        description="要加载的附件名称",
        update=update_selected_attachable)
    attachables: CollectionProperty(
        type=MCBLEND_DbEntry,
        description="已加载的附件列表")
    attachable_render_controllers: CollectionProperty(
        type=MCBLEND_AttachableRenderController,
        description="该附件的渲染控制器列表")
