package com.yuzhou.service;

import com.yuzhou.domain.entity.Orders;
import com.yuzhou.service.dto.OrderCreateDTO;

import java.util.List;
import java.util.Map;

public interface OrderService {

    Map<String, Object> create(Long userId, OrderCreateDTO dto);

    void pay(Long userId, Long orderId);

    void cancel(Long userId, Long orderId);

    List<Orders> list(Long userId, Integer status);

    Map<String, Object> detail(Long userId, Long orderId);
}
