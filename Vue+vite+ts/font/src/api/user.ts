import request from "./index"

// 用户登录
export function login(data: { username: string; password: string }) {
    return request.post("/user/login", data)
}

// 获取用户信息
export function getUserInfo() {
    return request.get("/user/info")
}
