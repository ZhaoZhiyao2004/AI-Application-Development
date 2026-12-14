"""Day 01 订正版。示例只处理字符串，不读取影像或训练模型。"""

# 练习 1：按位置取出单个字符
file = "image_052.tif"
print(file[0])
print(file[2])
print(file[-1])
print(file[-4])
print(file[7])

# 练习 2：正向切片的结束位置不包含在结果中
print(file[:5])
print(file[6:9])
print(file[-3:])
print(file[-4:])
print(file[:-4])
print(file[::-1])

# 练习 3：用模拟数据打印训练日志
epoch = 8
total_epoch = 100
loss = 0.03456789
accuracy = 0.956789
iou = 0.607534
train_time = 125.6789

print(f"当前训练轮次：{epoch}/{total_epoch}")
print(f"训练进度：{epoch / total_epoch:.2%}")
print(f"损失值：{loss:.4f}")
print(f"准确率：{accuracy:.2%}")
print(f"水体IoU：{iou:.2%}")
print(f"本轮训练耗时：{train_time:.2f}秒")
print(f"模型保存名称：unet_epoch_{epoch:03d}.pth")
