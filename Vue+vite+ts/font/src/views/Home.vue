<template>
    <el-container>
      <el-header>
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
      </el-header>
      <el-container>
        <el-aside width="250px">
            <el-radio-group v-model="isCollapse" style="margin-bottom: 20px">
              <el-radio-button :value="false">expand</el-radio-button>
              <el-radio-button :value="true">collapse</el-radio-button>
            </el-radio-group>
            <el-menu
                default-active="2"
                class="el-menu-vertical-demo"
                :collapse="isCollapse"
                @open="handleOpen"
                @close="handleClose"
            >
              <el-sub-menu index="1">
                <template #title>
                  <el-icon><location /></el-icon>
                  <span>Navigator One</span>
                </template>
                <el-menu-item-group>
                  <template #title><span>Group One</span></template>
                  <el-menu-item index="1-1">item one</el-menu-item>
                  <el-menu-item index="1-2">item two</el-menu-item>
                </el-menu-item-group>
                <el-menu-item-group title="Group Two">
                  <el-menu-item index="1-3">item three</el-menu-item>
                </el-menu-item-group>
                <el-sub-menu index="1-4">
                  <template #title><span>item four</span></template>
                  <el-menu-item index="1-4-1">item one</el-menu-item>
                </el-sub-menu>
              </el-sub-menu>
              <el-menu-item index="2">
                <el-icon><icon-menu /></el-icon>
                <template #title>Navigator Two</template>
              </el-menu-item>
              <el-menu-item index="3" disabled>
                <el-icon><document /></el-icon>
                <template #title>Navigator Three</template>
              </el-menu-item>
              <el-menu-item index="4">
                <el-icon><setting /></el-icon>
                <template #title>Navigator Four</template>
              </el-menu-item>
            </el-menu>
        </el-aside>
        <el-main>
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
            <h2>系统设备管理</h2>
            <el-button type="primary" @click="showAddDialog = true">新增设备</el-button>
          </div>
          <el-table :data="deviceList" style="width: 100%">
            <el-table-column prop="name" label="设备名称" width="180" />
            <el-table-column prop="type" label="设备类型" width="180" />
            <el-table-column prop="status" label="状态" width="120" />
            <el-table-column label="操作" width="200">
              <template #default="scope">
                <el-button size="small" @click="editDevice(scope.row)">编辑</el-button>
                <el-button size="small" type="danger" @click="deleteDevice(scope.row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
          <!-- 新增/编辑设备弹窗 -->
          <el-dialog :title="editMode ? '编辑设备' : '新增设备'" v-model="showAddDialog">
            <el-form :model="deviceForm" label-width="80px">
              <el-form-item label="设备名称">
                <el-input v-model="deviceForm.name" placeholder="请输入设备名称" />
              </el-form-item>
              <el-form-item label="设备类型">
                <el-input v-model="deviceForm.type" placeholder="请输入设备类型" />
              </el-form-item>
              <el-form-item label="状态">
                <el-select v-model="deviceForm.status" placeholder="请选择状态">
                  <el-option label="在线" value="在线" />
                  <el-option label="离线" value="离线" />
                </el-select>
              </el-form-item>
            </el-form>
            <template #footer>
              <el-button @click="showAddDialog = false">取消</el-button>
              <el-button type="primary" @click="saveDevice">保存</el-button>
            </template>
          </el-dialog>
        </el-main>
      </el-container>
    </el-container>
</template>

<style scoped>
.el-header {
  background-color: #f5f5f5;
  height: 100px;
  border: 1px solid black;
}



.el-aside {
  background-color: #f5f5f5;
  border: 1px solid black;
  height: calc(100vh - 100px);
  overflow: hidden;
}
.el-menu-vertical-demo:not(.el-menu--collapse) {
  width: 100%;
  max-height: 100vh; /* 或其他父容器高度 */
  overflow: hidden;  /* 内容超出隐藏 */
}
.el-menu.el-menu--vertical.el-menu--collapse.el-menu-vertical-demo {
  min-width: 90px;
}



.el-main {
  background-color: #f5f5f5;
  border: 1px solid black;
}
</style>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import {Document, Menu as IconMenu, Location, Setting,} from '@element-plus/icons-vue'
import { login } from "../api/user"

const logininfo = reactive({
  username: "",
  password: ""
})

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


const isCollapse = ref(true)
const handleOpen = (key: string, keyPath: string[]) => {
  console.log(key, keyPath)
}
const handleClose = (key: string, keyPath: string[]) => {
  console.log(key, keyPath)
}

// 设备管理相关
import { ElMessage } from 'element-plus'
const deviceList = ref([
  { id: 1, name: '打印机', type: '外设', status: '在线' },
  { id: 2, name: '路由器', type: '网络设备', status: '离线' },
])
const showAddDialog = ref(false)
const editMode = ref(false)
const deviceForm = reactive({
  id: undefined as number | undefined,
  name: '',
  type: '',
  status: '',
})
function resetForm() {
  deviceForm.id = undefined
  deviceForm.name = ''
  deviceForm.type = ''
  deviceForm.status = ''
}
function saveDevice() {
  if (!deviceForm.name || !deviceForm.type || !deviceForm.status) {
    ElMessage.error('请填写完整信息')
    return
  }
  if (editMode.value) {
    // 编辑
    const idx = deviceList.value.findIndex(d => d.id === deviceForm.id)
    if (idx !== -1) deviceList.value[idx] = { ...deviceForm }
    ElMessage.success('设备信息已更新')
  } else {
    // 新增
    deviceList.value.push({ ...deviceForm, id: Date.now() })
    ElMessage.success('设备已添加')
  }
  showAddDialog.value = false
  resetForm()
  editMode.value = false
}
function editDevice(row: any) {
  deviceForm.id = row.id
  deviceForm.name = row.name
  deviceForm.type = row.type
  deviceForm.status = row.status
  editMode.value = true
  showAddDialog.value = true
}
function deleteDevice(row: any) {
  deviceList.value = deviceList.value.filter(d => d.id !== row.id)
  ElMessage.success('设备已删除')
}
</script>
