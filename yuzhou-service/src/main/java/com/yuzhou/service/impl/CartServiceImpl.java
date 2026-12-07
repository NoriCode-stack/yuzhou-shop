package com.yuzhou.service.impl;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.domain.entity.CartItem;
import com.yuzhou.domain.entity.Product;
import com.yuzhou.domain.mapper.CartItemMapper;
import com.yuzhou.domain.mapper.ProductMapper;
import com.yuzhou.service.CartService;
import com.yuzhou.service.dto.CartItemDTO;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.math.BigDecimal;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@RequiredArgsConstructor
public class CartServiceImpl implements CartService {

    private final CartItemMapper cartItemMapper;
    private final ProductMapper productMapper;

    @Override
    public List<Map<String, Object>> list(Long userId) {
        List<CartItem> items = cartItemMapper.selectList(
                Wrappers.<CartItem>lambdaQuery().eq(CartItem::getUserId, userId).orderByDesc(CartItem::getCreateTime));
        List<Map<String, Object>> result = new ArrayList<>();
        for (CartItem item : items) {
            Product product = productMapper.selectById(item.getProductId());
            if (product == null) {
                continue;
            }
            Map<String, Object> map = new HashMap<>();
            map.put("id", item.getId());
            map.put("productId", product.getId());
            map.put("name", product.getName());
            map.put("mainImage", product.getMainImage());
            map.put("price", product.getPrice());
            map.put("quantity", item.getQuantity());
            map.put("checked", item.getChecked());
            map.put("subtotal", product.getPrice().multiply(BigDecimal.valueOf(item.getQuantity())));
            map.put("stock", product.getStock());
            result.add(map);
        }
        return result;
    }

    @Override
    public void add(Long userId, CartItemDTO dto) {
        Product product = productMapper.selectById(dto.getProductId());
        if (product == null || product.getStatus() == 0) {
            throw new BizException("商品不存在或已下架");
        }
        CartItem exist = cartItemMapper.selectOne(Wrappers.<CartItem>lambdaQuery()
                .eq(CartItem::getUserId, userId)
                .eq(CartItem::getProductId, dto.getProductId())
                .eq(dto.getSkuId() != null, CartItem::getSkuId, dto.getSkuId()));
        if (exist != null) {
            exist.setQuantity(exist.getQuantity() + dto.getQuantity());
            cartItemMapper.updateById(exist);
            return;
        }
        CartItem item = new CartItem();
        item.setUserId(userId);
        item.setProductId(dto.getProductId());
        item.setSkuId(dto.getSkuId());
        item.setQuantity(dto.getQuantity());
        item.setChecked(1);
        cartItemMapper.insert(item);
    }

    @Override
    public void updateQuantity(Long userId, Long id, Integer quantity) {
        CartItem item = cartItemMapper.selectById(id);
        if (item == null || !item.getUserId().equals(userId)) {
            throw new BizException("购物车记录不存在");
        }
        if (quantity == null || quantity < 1) {
            throw new BizException("数量至少为1");
        }
        item.setQuantity(quantity);
        cartItemMapper.updateById(item);
    }

    @Override
    public void remove(Long userId, Long id) {
        CartItem item = cartItemMapper.selectById(id);
        if (item == null || !item.getUserId().equals(userId)) {
            throw new BizException("购物车记录不存在");
        }
        cartItemMapper.deleteById(id);
    }

    @Override
    public void clear(Long userId) {
        cartItemMapper.delete(Wrappers.<CartItem>lambdaQuery().eq(CartItem::getUserId, userId));
    }
}
