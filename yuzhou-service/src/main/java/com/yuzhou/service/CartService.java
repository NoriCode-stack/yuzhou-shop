package com.yuzhou.service;

import com.yuzhou.service.dto.CartItemDTO;

import java.util.List;
import java.util.Map;

public interface CartService {

    List<Map<String, Object>> list(Long userId);

    void add(Long userId, CartItemDTO dto);

    void updateQuantity(Long userId, Long id, Integer quantity);

    void remove(Long userId, Long id);

    void clear(Long userId);
}
