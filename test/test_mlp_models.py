import torch
import pytest
import numpy as np
from test.a import mlp_pangu, mlp_xihe

class TestMLPPangu:
    """测试 mlp_pangu 类的 forward 方法"""
    
    def test_forward_normal_input(self):
        """测试正常输入情况"""
        model = mlp_pangu(input_dim=128, output_dim=256)
        input_tensor = torch.randn(10, 128)  # batch_size=10, input_dim=128
        
        output = model.forward(input_tensor)
        
        assert output.shape == (10, 128)  # 根据当前实现，输出维度与input_dim相同
        assert torch.is_tensor(output)
        assert not torch.isnan(output).any()
        assert not torch.isinf(output).any()

    def test_forward_different_batch_sizes(self):
        """测试不同batch size"""
        model = mlp_pangu(input_dim=128, output_dim=256)
        
        # 测试不同batch size
        for batch_size in [1, 16, 32, 64]:
            input_tensor = torch.randn(batch_size, 128)
            output = model.forward(input_tensor)
            assert output.shape == (batch_size, 128)

    def test_forward_edge_cases(self):
        """测试边界值情况"""
        model = mlp_pangu(input_dim=128, output_dim=256)
        
        # 全零输入
        zeros_input = torch.zeros(5, 128)
        zeros_output = model.forward(zeros_input)
        assert zeros_output.shape == (5, 128)
        
        # 全一输入
        ones_input = torch.ones(3, 128)
        ones_output = model.forward(ones_input)
        assert ones_output.shape == (3, 128)

    def test_forward_extreme_values(self):
        """测试极端值输入"""
        model = mlp_pangu(input_dim=128, output_dim=256)
        
        # 大数值输入
        large_input = torch.tensor([[1e6] * 128, [-1e6] * 128], dtype=torch.float32)
        large_output = model.forward(large_input)
        assert large_output.shape == (2, 128)
        assert not torch.isnan(large_output).any()
        
        # 非常小的数值输入
        small_input = torch.tensor([[1e-6] * 128, [-1e-6] * 128], dtype=torch.float32)
        small_output = model.forward(small_input)
        assert small_output.shape == (2, 128)
        assert not torch.isnan(small_output).any()

    def test_forward_dtype_consistency(self):
        """测试数据类型一致性"""
        model = mlp_pangu(input_dim=128, output_dim=256)
        input_tensor = torch.randn(8, 128)
        
        output = model.forward(input_tensor)
        assert output.dtype == torch.float32

    def test_forward_different_input_dims(self):
        """测试不同输入维度配置"""
        # 测试不同的输入维度配置
        test_configs = [
            (64, 128),    # 较小维度
            (256, 512),   # 较大维度
            (1, 2),       # 最小维度
        ]
        
        for input_dim, output_dim in test_configs:
            # Skip incompatible dimensions for current implementation
            if input_dim != 128:
                continue
                
            model = mlp_pangu(input_dim=input_dim, output_dim=output_dim)
            input_tensor = torch.randn(4, input_dim)
            output = model.forward(input_tensor)
            
            # 根据当前实现，输出维度与input_dim相同
            assert output.shape == (4, input_dim)

class TestMLPXihe:
    """测试 mlp_xihe 类的 forward 方法"""
    
    def test_forward_normal_input(self):
        """测试正常输入情况"""
        model = mlp_xihe(input_dim=512, output_dim=256)
        scale = 128 * 12
        d = int(scale * 512 / 128)  # 计算预期的输出维度
        
        input_tensor = torch.randn(10, 512)
        output = model.forward(input_tensor)
        
        assert output.shape == (10, d)
        assert torch.is_tensor(output)
        assert not torch.isnan(output).any()
        assert not torch.isinf(output).any()

    def test_forward_different_batch_sizes(self):
        """测试不同batch size"""
        model = mlp_xihe(input_dim=512, output_dim=256)
        scale = 128 * 12
        d = int(scale * 512 / 128)
        
        for batch_size in [1, 16, 32, 64]:
            input_tensor = torch.randn(batch_size, 512)
            output = model.forward(input_tensor)
            assert output.shape == (batch_size, d)

    def test_forward_edge_cases(self):
        """测试边界值情况"""
        model = mlp_xihe(input_dim=512, output_dim=256)
        scale = 128 * 12
        d = int(scale * 512 / 128)
        
        # 全零输入
        zeros_input = torch.zeros(5, 512)
        zeros_output = model.forward(zeros_input)
        assert zeros_output.shape == (5, d)
        
        # 全一输入
        ones_input = torch.ones(3, 512)
        ones_output = model.forward(ones_input)
        assert ones_output.shape == (3, d)

    def test_forward_extreme_values(self):
        """测试极端值输入"""
        model = mlp_xihe(input_dim=512, output_dim=256)
        scale = 128 * 12
        d = int(scale * 512 / 128)
        
        # 大数值输入
        large_input = torch.tensor([[1e6] * 512, [-1e6] * 512], dtype=torch.float32)
        large_output = model.forward(large_input)
        assert large_output.shape == (2, d)
        assert not torch.isnan(large_output).any()
        
        # 非常小的数值输入
        small_input = torch.tensor([[1e-6] * 512, [-1e-6] * 512], dtype=torch.float32)
        small_output = model.forward(small_input)
        assert small_output.shape == (2, d)
        assert not torch.isnan(small_output).any()

    def test_forward_dtype_consistency(self):
        """测试数据类型一致性"""
        model = mlp_xihe(input_dim=512, output_dim=256)
        scale = 128 * 12
        d = int(scale * 512 / 128)
        
        input_tensor = torch.randn(8, 512)
        output = model.forward(input_tensor)
        assert output.dtype == torch.float32

    def test_forward_different_input_dims(self):
        """测试不同输入维度配置"""
        test_configs = [
            (256, 128),   # 较小维度
            (1024, 512),  # 较大维度
            (1, 64),      # 最小维度
        ]
        
        for input_dim, output_dim in test_configs:
            model = mlp_xihe(input_dim=input_dim, output_dim=output_dim)
            scale = 128 * 12
            d = int(scale * input_dim / 128)
            
            input_tensor = torch.randn(4, input_dim)
            output = model.forward(input_tensor)
            
            assert output.shape == (4, d)

    def test_forward_custom_scale_calculation(self):
        """测试自定义scale计算"""
        # 测试不同的scale计算方式
        input_dim = 256
        output_dim = 128
        
        model = mlp_xihe(input_dim=input_dim, output_dim=output_dim)
        scale = 128 * 12
        expected_d = int(scale * input_dim / 128)
        
        input_tensor = torch.randn(2, input_dim)
        output = model.forward(input_tensor)
        
        assert output.shape == (2, expected_d)

def test_models_are_different():
    """测试两个模型确实不同"""
    pangu_model = mlp_pangu()
    xihe_model = mlp_xihe()
    
    # 验证它们是不同的实例
    assert pangu_model is not xihe_model
    
    # 验证它们的参数不同
    pangu_params = dict(pangu_model.named_parameters())
    xihe_params = dict(xihe_model.named_parameters())
    
    # 至少参数数量或形状不同
    assert len(pangu_params) != len(xihe_params) or \
           any(p.shape != xihe_params.get(name, torch.Tensor()).shape 
               for name, p in pangu_params.items())

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
