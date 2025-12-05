class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        """计算平均值
        
        Args:
            data: 数据列表
            
        Returns:
            float: 平均值
            
        Raises:
            ValueError: 如果数据列表为空
        """
        if not data:  # 检查空列表
            raise ValueError("数据列表不能为空")
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        """计算准确率
        
        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表
            
        Returns:
            float: 准确率 (0.0 到 1.0)
            
        Raises:
            ValueError: 如果列表为空或长度不一致
        """
        # 检查空列表
        if not y_true or not y_pred:
            raise ValueError("标签列表不能为空")
        
        # 检查长度是否一致
        if len(y_true) != len(y_pred):
            raise ValueError(f"列表长度不一致: y_true长度={len(y_true)}, y_pred长度={len(y_pred)}")
        
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        """添加指标结果"""
        self.results.append((name, value))
    
    def get_results(self):
        """获取所有指标结果"""
        return self.results
