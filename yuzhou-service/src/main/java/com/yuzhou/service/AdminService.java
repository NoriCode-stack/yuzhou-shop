package com.yuzhou.service;

import com.yuzhou.domain.entity.Orders;
import com.yuzhou.domain.entity.Product;

import java.math.BigDecimal;
import java.util.List;
import java.util.Map;

public interface AdminService {

    Map<String, Object> stats();

    List<Orders> orders(Integer status);

    void ship(Long orderId);

    List<Product> products(String keyword);

    void updateProduct(Long id, BigDecimal price, Integer stock, Integer status);
}
