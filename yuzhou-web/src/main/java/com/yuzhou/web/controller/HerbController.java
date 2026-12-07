package com.yuzhou.web.controller;

import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.yuzhou.common.exception.BizException;
import com.yuzhou.common.result.R;
import com.yuzhou.domain.entity.HerbBatch;
import com.yuzhou.domain.mapper.HerbBatchMapper;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Tag(name = "药材溯源", description = "按批次号查询中药材检测与种植信息")
@RestController
@RequestMapping("/api/herb")
@RequiredArgsConstructor
public class HerbController {

    private final HerbBatchMapper herbBatchMapper;

    @Operation(summary = "按批次号溯源")
    @GetMapping("/batch/{batchNo}")
    public R<HerbBatch> byBatchNo(@PathVariable String batchNo) {
        HerbBatch batch = herbBatchMapper.selectOne(Wrappers.<HerbBatch>lambdaQuery()
                .eq(HerbBatch::getBatchNo, batchNo));
        if (batch == null) {
            throw new BizException("未查询到该批次，请核对批次号");
        }
        return R.ok(batch);
    }

    @Operation(summary = "查询某商品的全部溯源批次")
    @GetMapping("/product/{productId}")
    public R<List<HerbBatch>> byProduct(@PathVariable Long productId) {
        return R.ok(herbBatchMapper.selectList(Wrappers.<HerbBatch>lambdaQuery()
                .eq(HerbBatch::getProductId, productId)));
    }
}
