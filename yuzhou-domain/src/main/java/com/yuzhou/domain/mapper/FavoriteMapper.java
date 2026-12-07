package com.yuzhou.domain.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.yuzhou.domain.entity.Favorite;
import org.apache.ibatis.annotations.Mapper;

@Mapper
public interface FavoriteMapper extends BaseMapper<Favorite> {
}
