package com.yuzhou.domain.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.yuzhou.domain.entity.CartItem;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface CartItemMapper extends BaseMapper<CartItem> {
}
