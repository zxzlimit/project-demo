<template>
  <el-form label-height="120px">
    <el-form-item label="用户名">
      <el-input v-model="logininfo.username" placeholder="请输入用户名" />
    </el-form-item>

    <el-form-item label="密码">
      <el-input v-model="logininfo.password" type="password" placeholder="请输入密码" show-password />
    </el-form-item>

    <el-form-item>
      <el-button type="primary" @click="doLogin">登录</el-button>
    </el-form-item>
  </el-form>
</template>

<style scoped>

</style>

<script setup lang="ts">
import { reactive } from 'vue'
import { login } from "../api/user"

const logininfo = reactive({
  username: "",
  password: ""
})

console.log(logininfo)

const doLogin = async () => {
  try {
    const res = await login( logininfo )
    console.log("登录响应:", res)
    // 保存 token
    localStorage.setItem("token", res.data)
    // 用保存的 token 请求用户信息
  } catch (err) {
    console.error("登录失败:", err)
  }
}
</script>
