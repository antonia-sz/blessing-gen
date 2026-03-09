#!/usr/bin/env python3
"""
节日祝福语生成器 - OpenClaw Skill（模板版）
无需外部API，使用本地模板生成
"""

import sys
import json
import random

# 节日配置
FESTIVALS = {
    'spring': {'name': '春节', 'emoji': '🧧'},
    'lantern': {'name': '元宵', 'emoji': '🏮'},
    'qingming': {'name': '清明', 'emoji': '🌿'},
    'labor': {'name': '劳动节', 'emoji': '👷'},
    'youth': {'name': '青年节', 'emoji': '🔥'},
    'children': {'name': '儿童节', 'emoji': '🎈'},
    'dragon': {'name': '端午', 'emoji': '🐲'},
    'qixi': {'name': '七夕', 'emoji': '💕'},
    'midautumn': {'name': '中秋', 'emoji': '🥮'},
    'teacher': {'name': '教师节', 'emoji': '👨‍🏫'},
    'national': {'name': '国庆', 'emoji': '🇨🇳'},
    'double11': {'name': '光棍节', 'emoji': '👀'},
    'christmas': {'name': '圣诞', 'emoji': '🎄'},
    'newyear': {'name': '元旦', 'emoji': '🎆'}
}

# 祝福语模板
TEMPLATES = {
    'spring': {
        'elder': [
            "{name}，新春佳节到，愿您身体健康，笑口常开，福气满满！{emoji}",
            "亲爱的{name}，祝您春节快乐，万事如意，平安喜乐！{emoji}",
            "{name}，愿新的一年里，幸福安康，吉祥如意！{emoji}"
        ],
        'peer': [
            "{name}，新年快乐！愿我们友谊长存，一起加油！{emoji}",
            "嗨{name}，春节快乐！新的一年，继续一起搞事情！{emoji}",
            "{name}，祝新年快乐，事业有成，爱情甜蜜！{emoji}"
        ],
        'junior': [
            "{name}，春节快乐！学业进步，天天向上！{emoji}",
            "小{name}，新年快乐！愿你健康快乐成长！{emoji}",
            "{name}，祝新年学习进步，梦想成真！{emoji}"
        ]
    },
    'midautumn': {
        'elder': [
            "{name}，中秋佳节，愿您月圆人圆，幸福美满！{emoji}",
            "亲爱的{name}，祝您中秋节快乐，身体健康！{emoji}",
            "{name}，愿这轮明月带去我的祝福，中秋快乐！{emoji}"
        ],
        'peer': [
            "{name}，中秋快乐！一起吃月饼赏月啊！{emoji}",
            "嗨{name}，月圆人团圆，中秋快乐！{emoji}",
            "{name}，祝你中秋快乐，事业如满月！{emoji}"
        ],
        'junior': [
            "{name}，中秋节快乐！记得吃月饼哦！{emoji}",
            "小{name}，中秋快乐！愿你像月亮一样圆满！{emoji}",
            "{name}，祝中秋快乐，学习进步！{emoji}"
        ]
    },
    'default': {
        'elder': [
            "{name}，{festival}到了，祝您身体健康，万事如意！{emoji}",
            "亲爱的{name}，{festival}快乐！愿您笑口常开！{emoji}",
            "{name}，在这个{festival}，愿幸福安康常伴您左右！{emoji}"
        ],
        'peer': [
            "{name}，{festival}快乐！一起庆祝吧！{emoji}",
            "嗨{name}，{festival}到了，祝你一切顺利！{emoji}",
            "{name}，{festival}快乐！愿友谊长存！{emoji}"
        ],
        'junior': [
            "{name}，{festival}快乐！开心每一天！{emoji}",
            "小{name}，{festival}到了，祝你快乐成长！{emoji}",
            "{name}，{festival}快乐！学习进步！{emoji}"
        ]
    }
}


def generate_blessing(name, festival, seniority='peer', situation='', occasion='warm', style='normal', use_zodiac=True):
    """生成祝福语"""
    
    festival_info = FESTIVALS.get(festival, {'name': '节日', 'emoji': '🎉'})
    
    # 获取模板
    templates = TEMPLATES.get(festival, TEMPLATES['default'])
    festival_templates = templates.get(seniority, templates['peer'])
    
    # 随机选择3条
    selected = random.sample(festival_templates, min(3, len(festival_templates)))
    
    # 格式化
    blessings = []
    for i, template in enumerate(selected, 1):
        text = template.format(
            name=name,
            festival=festival_info['name'],
            emoji=festival_info['emoji']
        )
        
        # 根据场合调整
        if occasion == 'formal':
            text = text.replace('嗨', '尊敬的').replace('一起搞事情', '共创辉煌')
        elif occasion == 'humor':
            text = text + ' （皮一下很开心）'
        
        blessings.append(text)
    
    return blessings


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("Usage: python blessing_gen.py '<json_params>'")
        print("Example: python blessing_gen.py '{\"name\":\"妈妈\",\"festival\":\"spring\",\"seniority\":\"elder\"}'")
        sys.exit(1)
    
    try:
        params = json.loads(sys.argv[1])
        blessings = generate_blessing(**params)
        
        print(json.dumps({
            'success': True,
            'blessings': blessings
        }, ensure_ascii=False, indent=2))
        
    except Exception as e:
        print(json.dumps({
            'success': False,
            'error': str(e)
        }, ensure_ascii=False))


if __name__ == '__main__':
    main()
