package com.yuzhou.service;

import com.yuzhou.domain.entity.ServiceMessage;

import java.util.List;
import java.util.Map;

/**
 * 在线客服：用户提问、客服回复、会话列表
 */
public interface ServiceChatService {

    /** 用户发送一条咨询，返回刚写入的消息 */
    ServiceMessage sendByUser(Long userId, String content);

    /** 用户查看自己的会话，同时把客服回复标记为已读 */
    List<ServiceMessage> listForUser(Long userId);

    /** 客服后台：按用户汇总的会话列表，含最后一条消息与未读数 */
    List<Map<String, Object>> conversations();

    /** 客服后台：某个用户的完整消息，同时把用户消息标记为已读 */
    List<ServiceMessage> listForAdmin(Long userId);

    /** 客服回复 */
    ServiceMessage reply(Long userId, String content);
}
