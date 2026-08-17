# path_recommender.py
# 学习路径推荐算法（拓扑排序）

def recommend_path(student_id, job_name):
    """
    根据学生已掌握技能，推荐学习路径
    返回包含 nodes 和 edges 的字典
    """
    # ---------- 硬编码技能图（先修关系）----------
    skill_graph = {
        "Java基础": [],
        "面向对象": ["Java基础"],
        "数据结构": ["Java基础"],
        "MySQL": [],
        "JDBC": ["Java基础", "MySQL"],
        "SpringBoot": ["面向对象", "JDBC"],
        "Redis": [],
        "SpringBoot整合Redis": ["SpringBoot", "Redis"],
        "Linux基础": [],
        "Docker": ["Linux基础"],
        "项目部署": ["SpringBoot整合Redis", "Docker"]
    }

    # 模拟学生已掌握技能（后续可根据 student_id 查询）
    student_mastered = {"Java基础", "MySQL", "Redis", "Linux基础"}
    # -------------------------------------------------

    # 1. 构建 nodes：每个技能及其掌握状态
    nodes = []
    for skill in skill_graph:
        status = "已掌握" if skill in student_mastered else "未掌握"
        nodes.append({
            "id": skill,
            "status": status
        })

    # 2. 构建 edges：学习先后关系（先修 → 后学）
    edges = []
    for skill, prereqs in skill_graph.items():
        for pre in prereqs:
            edges.append({
                "from": pre,
                "to": skill
            })

    # 3. 拓扑排序生成推荐顺序（仅推荐未掌握的，且先修已满足）
    # 先计算入度（只考虑未掌握的先修）
    in_degree = {skill: 0 for skill in skill_graph}
    for skill, prereqs in skill_graph.items():
        for pre in prereqs:
            if pre not in student_mastered:
                in_degree[skill] += 1
        # 如果技能已掌握，则设为 -1 排除
        if skill in student_mastered:
            in_degree[skill] = -1

    # 初始可用（入度为0且未掌握）
    available = [s for s, d in in_degree.items() if d == 0]
    learn_order = []
    while available:
        current = available.pop(0)
        learn_order.append(current)
        for skill, prereqs in skill_graph.items():
            if current in prereqs:
                in_degree[skill] -= 1
                if in_degree[skill] == 0:
                    available.append(skill)

    # 4. 组装返回结果
    result = {
        "student_id": student_id,
        "job_name": job_name,
        "nodes": nodes,
        "edges": edges,
        "recommended_sequence": learn_order,   # 推荐的技能学习顺序
        "total_skills": len(skill_graph),
        "mastered_count": len(student_mastered)
    }
    return result