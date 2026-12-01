//
//  DigitalDownloadLink+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".DigitalDownloadLink+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface DigitalDownloadLink (CoreDataProperties)

+ (NSFetchRequest<DigitalDownloadLink *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSDate *deletedAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *orderItemId;
@property (nullable, nonatomic, copy) NSString *photoId;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, copy) NSString *url;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItem *> *orderItemList;

@end

@interface DigitalDownloadLink (CoreDataGeneratedAccessors)

- (void)insertObject:(OrderItem *)value inOrderItemListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderItemListAtIndex:(NSUInteger)idx;
- (void)insertOrderItemList:(NSArray<OrderItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderItemListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderItemListAtIndex:(NSUInteger)idx withObject:(OrderItem *)value;
- (void)replaceOrderItemListAtIndexes:(NSIndexSet *)indexes withOrderItemList:(NSArray<OrderItem *> *)values;
- (void)addOrderItemListObject:(OrderItem *)value;
- (void)removeOrderItemListObject:(OrderItem *)value;
- (void)addOrderItemList:(NSOrderedSet<OrderItem *> *)values;
- (void)removeOrderItemList:(NSOrderedSet<OrderItem *> *)values;

@end

NS_ASSUME_NONNULL_END
