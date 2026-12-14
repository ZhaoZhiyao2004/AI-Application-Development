#练习题1

file = "image_052.tif"
print(file[0])
print(file[2])
print(file[-1])
print(file[-4])
for i in file:
    if i=="5":
        print(i)
#练习题2
print(file[:4])
print(file[6:8])
print(file[-3:])
print(file[-4:])
print(file[:8])
print(file[::-1])

#练习题3
epoch = 8
total_epoch = 100
loss = 0.03456789
accuracy = 0.956789
iou = 0.607534
train_time = 125.6789

print(f"当前训练轮次：{epoch}/{total_epoch}")
print(f"训练进度：{epoch/total_epoch:.2%}")
print(f"损失值：{loss:.4f}")
print(f"准确率：{accuracy:.2%}")
print(f"水体IoU：{iou:.2%}")
print(f"本轮训练耗时：{train_time:.2f}秒")
print(f"模型保存名称：{file}")
