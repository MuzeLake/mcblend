'''
中文显示名称表（汉化用）。

Mcblend 内部的枚举标识符、bl_idname、属性名、导出的 JSON 键名全部保持
英文不变 —— 任何与 Minecraft 文件格式或代码逻辑有关的值都不在这里改动。
本模块只提供“界面显示用”的中文文本：枚举下拉框的显示名、面板标题等。
'''

# 网格类型（operator_func.common.MeshType 的 value）
MESH_TYPE_NAMES = {
    'Cube': '方块',
    'Poly Mesh': '多边形网格',
}
MESH_TYPE_DESCS = {
    'Cube': '按 Minecraft 方块立方体导出的网格',
    'Poly Mesh': '按普通多边形网格导出的网格',
}

# 事件效果类型（object_data.EffectTypes 的 value）
EFFECT_TYPE_NAMES = {
    'Sound Effect': '音效',
    'Particle Effect': '粒子效果',
}
EFFECT_TYPE_DESCS = {
    'Sound Effect': '播放一段声音',
    'Particle Effect': '生成粒子效果',
}

# 模型原点（operator_func.common.ModelOriginType 的 value）
MODEL_ORIGIN_NAMES = {
    'world': '世界原点',
    'armature': '骨架原点',
}

# 动画循环方式（operator_func.common.AnimationLoopType 的 value）
ANIMATION_LOOP_NAMES = {
    'true': '循环',
    'false': '不循环',
    'hold_on_last_frame': '保持最后一帧',
}

# UV 遮罩类型（operator_func.texture_generator.UvMaskTypes 的 value）
UV_MASK_NAMES = {
    'Color Palette Mask': '调色板遮罩',
    'Gradient Mask': '渐变遮罩',
    'Ellipse Mask': '椭圆遮罩',
    'Rectangle Mask': '矩形遮罩',
    'Stripes Mask': '条纹遮罩',
    'Random Mask': '随机遮罩',
    'Color Mask': '颜色遮罩',
    'Mix Mask': '混合遮罩',
}

UV_MASK_DESCS = {
    'Color Palette Mask': '用调色板中的颜色生成纹理',
    'Gradient Mask': '沿两点方向生成渐变遮罩',
    'Ellipse Mask': '生成椭圆形遮罩',
    'Rectangle Mask': '生成矩形遮罩',
    'Stripes Mask': '生成条纹状遮罩',
    'Random Mask': '生成随机噪点遮罩',
    'Color Mask': '用单一颜色填充遮罩',
    'Mix Mask': '混合多个子遮罩',
}

# 混合遮罩的混合方式（operator_func.texture_generator.MixMaskMode 的 value）
MIX_MASK_MODE_NAMES = {
    'mean': '平均值',
    'min': '最小值',
    'max': '最大值',
    'median': '中位数',
}
MIX_MASK_MODE_DESCS = {
    'mean': '取各子遮罩的平均值',
    'min': '取各子遮罩的最小值',
    'max': '取各子遮罩的最大值',
    'median': '取各子遮罩的中位数',
}


def translate(value: str, mapping: dict) -> str:
    '''
    返回枚举值的显示文本。找不到映射时原样返回（保证不会崩）。
    '''
    return mapping.get(value, value)
