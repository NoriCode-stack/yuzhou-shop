package com.yuzhou.web.controller;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.Banner;
import com.yuzhou.domain.mapper.BannerMapper;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@Tag(name = "轮播图", description = "首页轮播")
@RestController
@RequestMapping("/api/banners")
@RequiredArgsConstructor
public class BannerController {

    private final BannerMapper bannerMapper;

    @Operation(summary = "首页轮播图列表")
    @GetMapping
    public R<List<Banner>> list() {
        return R.ok(bannerMapper.selectList(Wrappers.<Banner>lambdaQuery()
                .eq(Banner::getStatus, 1)
                .orderByAsc(Banner::getSort)));
    }
}
