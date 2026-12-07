package com.yuzhou.domain.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.time.LocalDate;

@Data
@TableName("herb_batch")
public class HerbBatch {
    @TableId(type = IdType.AUTO)
    private Long id;
    private Long productId;
    private String batchNo;
    private String herbName;
    private String plantBase;
    private LocalDate harvestDate;
    private String testReport;
    private String qualityGrade;
    private String traceDesc;
}
