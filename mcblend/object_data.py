# type: ignore
'''
Custom Blender objects with additional data for the objects and empties.
'''
from typing import Dict, List, Tuple
from enum import Enum

import bpy
from bpy.types import PropertyGroup
from bpy.props import (
    FloatProperty, IntVectorProperty, FloatVectorProperty,
    BoolProperty, CollectionProperty, EnumProperty, IntProperty,
    StringProperty)


from .operator_func.common import MeshType, AnimationLoopType, ModelOriginType
from .operator_func.typed_bpy_access import get_mcblend_events
from .common_data import MCBLEND_JustName
from .zh_names import (
    EFFECT_TYPE_NAMES, EFFECT_TYPE_DESCS,
    MESH_TYPE_NAMES, MESH_TYPE_DESCS)

# Animation properties
class EffectTypes(Enum):
    '''
    EffectTypes types of the effects in the event.
    '''
    SOUND_EFFECT='Sound Effect'
    PARTICLE_EFFECT='Particle Effect'

def list_effect_types_as_blender_enum(self, context):
    '''
    List effect types for EnumProperty.
    '''
    # pylint: disable=unused-argument
    return [
        (i.value, EFFECT_TYPE_NAMES[i.value], EFFECT_TYPE_DESCS[i.value])
        for i in EffectTypes]

class MCBLEND_EffectProperties(PropertyGroup):
    '''
    An effect of an event (sound or particles)
    '''
    effect_type: EnumProperty(
        items=list_effect_types_as_blender_enum,
        name='效果类型')
    effect: StringProperty(
        name="效果",
        description='效果名称',
        default='',
        maxlen=1024)
    locator: StringProperty(
        name="定位器",
        description='定位器名称',
        default='',
        maxlen=1024)
    pre_effect_script: StringProperty(
        name="效果前脚本",
        description='效果播放前执行的 Molang 脚本',
        default='',
        maxlen=2048)
    bind_to_actor: BoolProperty(
        name="绑定到实体",
        description=(
            "指定效果是否应直接生成在世界中，"
            "而不绑定到模型"),
        default=True)

def get_unused_event_name(base_name: str, i=1):
    '''
    Gets the name of event which is not used by any other event in the
    animation. Uses the base name and adds number at the end of it to find
    unique name with pattern :code:`{base_name}.{number:04}`.

    This function assumes there is an active event and active animation. It
    will throw errors without asserting these conditions.
    '''
    events = get_mcblend_events(bpy.context.scene)
    name = base_name
    while name in events.keys():
        name = f'{base_name}.{i:04}'
        i += 1
    return name

def _update_event_name(event, new_name: str):
    event['name'] = new_name


def _set_event_name(self: 'MCBLEND_EventProperties', value: str):
    events = get_mcblend_events(bpy.context.scene)
    # Empty name is no allowed
    if value == '':
        return

    # If name already in use rename the other uv group
    for other_event in events:
        if (  # Change the of the duplicate if there is one
                other_event.path_from_id() != self.path_from_id() and
                other_event.name == value):
            # Get starting name index
            i = 1
            base_name = value
            split_name = value.split('.')
            try:
                prev_i = int(split_name[-1])
                i = i if prev_i <= 0 else prev_i
                base_name = '.'.join(split_name[:-1])
            except ValueError:
                pass
            other_new_name = get_unused_event_name(base_name, i)
            _update_event_name(other_event, other_new_name)
            break
        _update_event_name(self, value)

def _get_event_name(self):
    if 'name' not in self:
        return ''
    return self['name']

class MCBLEND_EventProperties(PropertyGroup):
    '''
    A collection of sound and particle events.
    '''
    name: StringProperty(
        name="名称",
        description="事件名称",
        # The Add operator overwrites default value on creation to trigger the
        # update function
        default='',
        maxlen=1024, set=_set_event_name, get=_get_event_name)
    effects: CollectionProperty(
        type=MCBLEND_EffectProperties,
        name='音效')

    def get_effects_dict(self) -> Tuple[List[Dict], List[Dict]]:
        '''
        Returns tuple of two lists (sound effects, particle effects).
        '''
        sound_effects: List[Dict] = []
        particle_effects: List[Dict] = []
        for effect in self.effects:
            if effect.effect_type == EffectTypes.PARTICLE_EFFECT.value:
                result = {"effect": effect.effect}
                if effect.locator != '':
                    result["locator"] = effect.locator
                if effect.pre_effect_script != '':
                    result["pre_effect_script"] = (
                        effect.pre_effect_script)
                if not effect.bind_to_actor:
                    result["bind_to_actor"] = effect.bind_to_actor
                particle_effects.append(result)
            elif effect.effect_type == EffectTypes.SOUND_EFFECT.value:
                sound_effects.append({"effect": effect.effect})
            else:
                raise ValueError('未知的效果类型。')
        return sound_effects, particle_effects

class MCBLEND_TimelineMarkerProperties(PropertyGroup):
    '''Saves the data about a timeline marker.'''
    name: StringProperty(
        name="名称",
        description="时间轴标记名称",
        default="marker",
        maxlen=1024
    )
    frame: IntProperty(
        name="帧",
        default=0
    )

class MCBLEND_AnimationProperties(PropertyGroup):
    '''Properties of an animation template.'''
    name: StringProperty(
        name="名称",
        description="动画名称",
        default="animation",
        maxlen=1024
    )
    single_frame: BoolProperty(
        name="单帧",
        description=(
            "是否将该动画导出为单帧"),
        default=False,
    )
    skip_rest_poses: BoolProperty(
        name="跳过静止姿势",
        description=(
            "整个动画期间都保持静止姿势的骨骼变换是否应被忽略"),
        default=False,
    )
    override_previous_animation: BoolProperty(
        name="覆盖先前动画",
        description=(
            "设置 Minecraft 动画的 \"override_previous_animation\" 属性"),
        default=False,
    )
    anim_time_update: StringProperty(
        name="动画时间更新",
        description=(
            "设置 Minecraft 动画的 \"anim_time_update\" 值"),
        default="",
        maxlen=1024
    )
    interpolation_mode: EnumProperty(
        items=(
            ('AUTO', '自动', '使用从 Blender 关键帧自动检测的插值方式'),
            ('LINEAR', '线性', '强制所有关键帧使用线性插值'),
            ('SMOOTH', '平滑', '强制所有关键帧使用平滑插值'),
            ('STEP', '阶梯', '强制所有关键帧使用阶梯插值')
        ),
        name='插值模式',
        description='控制关键帧的插值方式',
        default='AUTO'
    )
    loop: EnumProperty(
        items=(
            (
                AnimationLoopType.TRUE.value, '循环',
                '动画循环播放'
            ),
            (
                AnimationLoopType.FALSE.value, '不循环',
                '动画播放结束后不影响实体'
            ),
            (
                AnimationLoopType.HOLD_ON_LAST_FRAME.value,
                '保持最后一帧',
                '动画结束后实体保持最后一帧的姿势'
            )
        ), name='循环方式')
    frame_start: IntProperty(
        name="起始帧",
        description="动画的第一帧",
        default=0,
        min=0
    )
    frame_current: IntProperty(
        name="当前帧",
        description="动画的当前帧",
        default=100,
        min=0
    )
    frame_end: IntProperty(
        name="结束帧",
        description="动画的最后一帧",
        default=100,
        min=0
    )
    timeline_markers: CollectionProperty(
        type=MCBLEND_TimelineMarkerProperties,
    )
    optimize_animation: BoolProperty(
        name="优化动画",
        description=(
            "移除冗余关键帧以减小动画文件体积"),
        default=False,
    )
    exclude_from_batch_exports: BoolProperty(
        name="从批量导出中排除",
        description="使用批量导出时跳过该动画",
        default=False,
    )
    optimization_error: FloatProperty(
        name="误差容限 (%)",
        description=(
            "优化允许的最大误差（数值越大优化越多，但精度越低）"),
        default=5.0,
        min=0.0,
        max=100.0,
    )
    nla_tracks: CollectionProperty(
        type=MCBLEND_JustName
    )
    frame_slice_pattern: StringProperty(
        name="额外帧",
        description=(
            '用于指定在标准关键帧之外还要收录的额外帧或帧区间的模式。'
            '格式以冒号分隔：\n\n'
            '- 起始:结束 - 收录从起始到结束（含）的所有整数帧。'
            '例如 "1:10" 会加入第 1~10 帧。\n'
            '- 起始:步长:结束 - 收录从起始到结束、步长为 STEP 的帧。'
            '例如 "1:2:10" 会加入第 1、3、5、7、9 帧。\n'
            '- 单帧 - 只收录一帧，例如 "1" 加入第 1 帧。\n'
            '- 起始: - 从起始到动画结尾的全部帧。\n'
            '- 起始:步长: - 从起始到动画结尾、按步长递增的全部帧。'
            '例如 "1:2:" 会加入第 1、3、5、7、9… 帧。\n\n'
            '可以用逗号分隔定义多个模式。例如 "1:5, 10:2:20, 25, 27" '
            '会收录第 1~5 帧、第 10、12…20 帧，以及第 25、27 帧'
        ),
        default="",
        maxlen=1024
    )
    action: StringProperty(
        name="动作",
        description="使用该动画时处于活动状态的动作。",
        default="",
        maxlen=1024
    )
    action_slot: IntProperty(
        name="动作槽",
        description=(
            "使用该动画时处于活动状态的动作槽的句柄。"),
        default=0,
    )


# Material properties
def list_mesh_types_as_blender_enum(self, context):
    '''List mesh types for EnumProperty.'''
    # pylint: disable=unused-argument
    return [
        (i.value, MESH_TYPE_NAMES[i.value], MESH_TYPE_DESCS[i.value])
        for i in MeshType]

class MCBLEND_FakeRcMaterialProperties(PropertyGroup):
    '''
    Pattern-material pair for MCBLEND_FakeRcProperties object.
    '''
    pattern: StringProperty(
        name="匹配模式",
        description=(
            "与骨骼名称匹配的模式，匹配到的骨骼将使用该材质"),
        default="", maxlen=1024)
    material: StringProperty(
        name="材质",
        description="该渲染控制器使用的材质名称",
        default="",
        maxlen=1024
    )

class MCBLEND_FakeRcProperties(PropertyGroup):
    '''
    Armature property group similar to Minecraft render controller used for
    generating Minecraft materials.
    '''
    texture: StringProperty(
        name="贴图",
        description="该渲染控制器使用的贴图名称",
        default="",
        maxlen=1024
    )
    materials: CollectionProperty(
        type=MCBLEND_FakeRcMaterialProperties, name='材质')

class MCBLEND_ObjectProperties(PropertyGroup):
    '''Custom properties of an object.'''
    # ARMATURE PROPERTIES (equivalent of minecraft model)
    model_name: StringProperty(
        name="模型名称",
        description="导出时使用的 Minecraft 模型名称",
        default="model",
        maxlen=1024
    )
    texture_template_resolution: IntProperty(
        name="模板分辨率",
        description=(
            "贴图尺寸中每单位长度对应的像素数"
        ),
        default=1,
        min=1,
        soft_max=5,
    )
    allow_expanding: BoolProperty(
        name="允许扩展贴图",
        description=(
            "自动 UV 映射是否允许扩大贴图尺寸"),
        default=True,
    )
    generate_texture: BoolProperty(
        name="生成贴图",
        description=(
            "自动 UV 映射是否生成贴图"
        ),
        default=True,
    )
    visible_bounds_offset: FloatVectorProperty(
        name="可见边界偏移",
        description=(
            "Minecraft 模型的 \"visible_bounds_offset\" 属性"),
        default=(0.0, 0.0, 0.0)
    )
    visible_bounds_width: FloatProperty(
        name="可见边界宽度",
        description=(
            "Minecraft 模型的 \"visible_bounds_width\" 属性"),
        default=1.0
    )
    visible_bounds_height: FloatProperty(
        name="可见边界高度",
        description=(
            "Minecraft 模型的 \"visible_bounds_height\" 属性"),
        default=1.0
    )
    texture_width: IntProperty(
        name="贴图宽度",
        description="Minecraft 模型的 \"texture_width\" 属性",
        default=64,
        min=1
    )
    texture_height: IntProperty(
        name="贴图高度",
        description="Minecraft 模型的 \"texture_height\" 属性",
        default=64,
        min=1
    )
    # RENDER CONTROLLERS (armature properties used for generating materials)
    render_controllers: CollectionProperty(
        type=MCBLEND_FakeRcProperties)
    # ANIMATIONS
    # Animation properties
    active_animation: IntProperty(default=0)
    animations: CollectionProperty(
        type=MCBLEND_AnimationProperties)

    # CUBE PROPERTIES
    mirror: BoolProperty(
        name="镜像",
        description=(
            "该方块在 Minecraft 模型中的 \"mirror\" 属性"),
        default=False,
    )
    uv_group: StringProperty(
        name="UV 组",
        description=(
            "该方块所属的 UV 组名称"),
        default="",
        maxlen=1024
    )
    inflate: FloatProperty(
        name="膨胀",
        description=(
            "该方块在 Minecraft 模型中的 \"inflate\" 值"),
        default=0.0
    )
    mesh_type: EnumProperty(
        items=list_mesh_types_as_blender_enum, # type: ignore
        name='网格类型')
    min_uv_size: IntVectorProperty(
        name="最小 UV 边界", default=(0, 0, 0), min=0,
        description=(
            "该方块 UV 图在宽度、高度、深度方向上的最小尺寸")
    )
    model_origin: EnumProperty(
        items=(
            (
                ModelOriginType.WORLD.value, '世界原点',
                '使用世界原点作为模型原点'
            ),
            (
                ModelOriginType.ARMATURE.value, '骨架原点',
                '使用骨架原点作为模型原点'
            ),
        ),
        name='模型原点',
        default=ModelOriginType.ARMATURE.value)

class MCBLEND_BoneProperties(PropertyGroup):
    '''
    Custom properties of a bone
    '''
    binding: StringProperty(
        name="绑定",
        description=(
            "该骨骼在 Minecraft 模型中的 \"binding\" 属性"),
        default="",
        maxlen=1024
    )
