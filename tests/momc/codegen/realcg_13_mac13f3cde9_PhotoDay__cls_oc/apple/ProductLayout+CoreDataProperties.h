//
//  ProductLayout+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".ProductLayout+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface ProductLayout (CoreDataProperties)

+ (NSFetchRequest<ProductLayout *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *labId;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) BOOL themeable;
@property (nullable, nonatomic, retain) NSSet<OrderItemProduct *> *associatedOIP;

@end

@interface ProductLayout (CoreDataGeneratedAccessors)

- (void)addAssociatedOIPObject:(OrderItemProduct *)value;
- (void)removeAssociatedOIPObject:(OrderItemProduct *)value;
- (void)addAssociatedOIP:(NSSet<OrderItemProduct *> *)values;
- (void)removeAssociatedOIP:(NSSet<OrderItemProduct *> *)values;

@end

NS_ASSUME_NONNULL_END
