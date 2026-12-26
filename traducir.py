import os

reemplazos = {
    # chat/index.vue
    "选择一个代理进行聊天": "Selecciona un agente para chatear",
    "确定清除记录?": "¿Seguro que quieres borrar el historial?",
    "清除聊天记录": "Borrar historial de chat",
    "导出聊天记录": "Exportar historial",
    "导入聊天记录": "Importar historial",
    "自动滚动": "Desplazamiento automático",
    "深度思考": "Razonamiento profundo",
    "联网查询": "Consulta en línea",
    "遇事不绝找小熊": "Si tienes dudas, pregunta al osito",
    "服务生成的所有内容均由人工智能模型生成，其生成内容的准确性和完整性无法保证，不代表我们的态度或观点":
        "Todo el contenido generado por el servicio proviene de modelos de IA; no se garantiza su exactitud ni integridad y no representa nuestra opinión.",
    # CreateAgentWindow.vue
    "创建模型": "Crear modelo",
    "必选": "Obligatorio",
    "输入名字": "Introduce el nombre",
    "选择一个模型": "Selecciona un modelo",
    "代练角色": "Rol del agente",
    "选择一个角色": "Selecciona un rol",
    "输入排序": "Introduce el orden",
    "确定": "Confirmar",
    # agent/index.vue
    "请完善模型信息！": "¡Completa la información del modelo!",
    "新增模型": "Nuevo modelo",
    "聊天次数": "Nº de chats",
    "最近一次运行": "Última ejecución",
    "确定要删除模型？": "¿Seguro que quieres eliminar el modelo?",
    "选项": "Opciones",
    "更改": "Cambiar",
    # SiteOperation.vue
    "对话": "Chat",
    "ai生图": "Generar imagen IA",
    # router
    "ai对话": "Chat IA",
    "首页": "Inicio",
    "聊天": "Chat",
    # sd/index.vue
    "正面提示词": "Prompt positivo",
    "负面提示词": "Prompt negativo",
    "翻译": "Traducir",
    "请输入描述词": "Introduce la descripción",
    "图片尺寸": "Tamaño de imagen",
    "高度": "Altura",
    "宽度": "Anchura",
    "生成数量": "Cantidad a generar",
    "采样步数": "Pasos de muestreo",
    "随机种子": "Semilla aleatoria",
    "生成模型": "Modelo de generación",
    "请选择模型": "Selecciona un modelo",
    "面部修复": "Restaurar rostro",
    "开启高清": "Activar HD",
    "高清级别": "Nivel HD",
    "关键词相关性": "Relevancia de palabras clave",
    "采样方法": "Método de muestreo",
    "生成图片": "Generar imagen",
    "中断": "Detener",
    "风格预设": "Estilos predefinidos",
    "写实风格": "Estilo realista",
    "甜美风格": "Estilo dulce",
    "性感风格": "Estilo sensual",
    "暂无预设": "Sin predefiniciones",
    # botones comunes
    "选择": "Seleccionar",
    "删除": "Eliminar",
    "是": "Sí",
    "否": "No",
    "代理": "Agentes",
    "名称": "Nombre",
    "大小": "Tamaño",
    "模型": "Modelo",
    "排序": "Orden",
}

extensiones = ('.vue', '.js', '.css', '.scss', '.html')
for root, _, files in os.walk('src'):
    for f in files:
        if f.endswith(extensiones):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as file:
                contenido = file.read()
            original = contenido
            for zh, es in reemplazos.items():
                contenido = contenido.replace(zh, es)
            if contenido != original:
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(contenido)
                print(f"✅ Traducido: {path}")

print("Listo.")
