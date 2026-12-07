package com.yuzhou.domain.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.yuzhou.domain.entity.Orders;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface OrdersMapper extends BaseMapper<Orders> {
}
