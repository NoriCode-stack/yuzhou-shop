package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.domain.entity.Orders;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.entity.User;
import com.yuzhou.domain.mapper.OrdersMapper;
import com.yuzhou.domain.mapper.ProductMapper;
import com.yuzhou.domain.mapper.UserMapper;
import com.yuzhou.service.AdminService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.StringUtils;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class AdminServiceImpl implements AdminService {

    private final OrdersMapper ordersMapper;
    private final ProductMapper productMapper;
    private final UserMapper userMapper;

    @Override
    public Map<String, Object> stats() {
        Map<String, Object> map = new HashMap<>();
        map.put("productCount", productMapper.selectCount(Wrappers.<Product>lambdaQuery().eq(Product::getStatus, 1)));
        map.put("orderCount", ordersMapper.selectCount(null));
        map.put("waitShipCount", ordersMapper.selectCount(Wrappers.<Orders>lambdaQuery().eq(Orders::getStatus, 1)));
        map.put("userCount", userMapper.selectCount(null));
        List<Orders> paid = ordersMapper.selectList(Wrappers.<Orders>lambdaQuery().in(Orders::getStatus, 1, 2, 3));
        BigDecimal amount = BigDecimal.ZERO;
        for (Orders o : paid) {
            amount = amount.add(o.getPayAmount());
        }
        map.put("salesAmount", amount);
        return map;
    }

    @Override
    public List<Orders> orders(Integer status) {
        return ordersMapper.selectList(Wrappers.<Orders>lambdaQuery()
                .eq(status != null, Orders::getStatus, status)
                .orderByDesc(Orders::getCreateTime));
    }

    @Override
    @Transactional(rollbackFor = Exception.class)
    public void ship(Long orderId) {
        Orders order = ordersMapper.selectById(orderId);
        if (order == null) {
            throw new BizException("订单不存在");
        }
        if (order.getStatus() != 1) {
            throw new BizException("只有已付款订单可以发货");
        }
        order.setStatus(2);
        order.setDeliveryTime(LocalDateTime.now());
        ordersMapper.updateById(order);
    }

    @Override
    public List<Product> products(String keyword) {
        return productMapper.selectList(Wrappers.<Product>lambdaQuery()
                .and(StringUtils.hasText(keyword), w -> w.like(Product::getName, keyword))
                .orderByAsc(Product::getId));
    }

    @Override
    public void updateProduct(Long id, BigDecimal price, Integer stock, Integer status) {
        Product product = productMapper.selectById(id);
        if (product == null) {
            throw new BizException("商品不存在");
        }
        if (price != null) {
            if (price.compareTo(BigDecimal.ZERO) <= 0) {
                throw new BizException("价格必须大于 0");
            }
            product.setPrice(price);
        }
        if (stock != null) {
            if (stock < 0) {
                throw new BizException("库存不能为负数");
            }
            product.setStock(stock);
        }
        if (status != null) {
            product.setStatus(status);
        }
        productMapper.updateById(product);
    }
}

