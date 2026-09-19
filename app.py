from flask import Flask, jsonify, request
from path_recommender import recommend_path
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # 允许所有跨域请求（开发环境推荐）
VALID_STUDENT_IDS = {"S001", "S002", "S003"}  # 后续可改为数据库查询

# ---------- 模拟差距分析（纯数据，无绘图） ----------
def analyze_gap(student_id, job_name):
    # 模拟数据（你可以稍后替换成真实逻辑）
    return {
        "student_id": student_id,
        "job_name": job_name,
        "gap_rate": 0.45,
        "missing_skills": ["SpringBoot", "Redis", "Docker"],
        "matched_skills": ["Java", "MySQL"],
        "total_skills": 10,
        "skill_details": [
            {"skill": "Java", "status": "达标", "gap": -0.1},
            {"skill": "SpringBoot", "status": "严重不足", "gap": 0.5}
        ],
        "chart_file": None
    }

def recommend_path(student_id, job_name):
    skill_graph = {
        "Java基础": [], "面向对象": ["Java基础"], "数据结构": ["Java基础"],
        "MySQL": [], "JDBC": ["Java基础", "MySQL"], "SpringBoot": ["面向对象", "JDBC"],
        "Redis": [], "SpringBoot整合Redis": ["SpringBoot", "Redis"],
        "Linux基础": [], "Docker": ["Linux基础"], "项目部署": ["SpringBoot整合Redis", "Docker"]
    }
    student_mastered = {"Java基础", "MySQL", "Redis", "Linux基础"}

    nodes = [{"id": s, "status": "已掌握" if s in student_mastered else "未掌握"} for s in skill_graph]
    edges = [{"from": pre, "to": skill} for skill, prereqs in skill_graph.items() for pre in prereqs]

    return {
        "student_id": student_id,
        "job_name": job_name,
        "nodes": nodes,
        "edges": edges,
        "total_skills": len(skill_graph),
        "mastered_count": len(student_mastered)
    }

# ---------- 路由 ----------
@app.route('/api/hello')
def hello():
    return jsonify({"message": "后端已启动"})

@app.route('/api/analyze_gap/<student_id>/<job_name>')
def gap_api(student_id, job_name):
    # 增加参数校验
    if not student_id or student_id.strip() == "" or student_id.upper() == "NULL":
        return jsonify({"error": "学号不能为空或非法"}), 400
    if student_id not in VALID_STUDENT_IDS:
        return jsonify({"error": f"学号 {student_id} 不存在"}), 404

    try:
        data = analyze_gap(student_id, job_name)
        return jsonify(data)
    except Exception as e:
        print("接口错误:", e)
        return jsonify({"error": str(e)}), 500

@app.route('/api/recommend_path/<student_id>/<job_name>')
def path_api(student_id, job_name):
    # 增加参数校验
    if not student_id or student_id.strip() == "" or student_id.upper() == "NULL":
        return jsonify({"error": "学号不能为空或非法"}), 400
    if student_id not in VALID_STUDENT_IDS:
        return jsonify({"error": f"学号 {student_id} 不存在"}), 404

    data = recommend_path(student_id, job_name)
    return jsonify(data)

@app.route('/api/analyze')
def analyze():
    student_id = request.args.get('student_id')
    job_name = request.args.get('job_name')

    # 增加参数校验
    if not student_id or student_id.strip() == "" or student_id.upper() == "NULL":
        return jsonify({"error": "学号不能为空或非法"}), 400
    if student_id not in VALID_STUDENT_IDS:
        return jsonify({"error": f"学号 {student_id} 不存在"}), 404

    result = analyze_gap(student_id, job_name)
    return jsonify(result)

@app.route('/api/recommend')
def recommend():
    student_id = request.args.get('student_id')
    job_name = request.args.get('job_name')

    # 增加参数校验
    if not student_id or student_id.strip() == "" or student_id.upper() == "NULL":
        return jsonify({"error": "学号不能为空或非法"}), 400
    if student_id not in VALID_STUDENT_IDS:
        return jsonify({"error": f"学号 {student_id} 不存在"}), 404

    result = recommend_path(student_id, job_name)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)