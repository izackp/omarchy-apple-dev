//
//  Order+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Order.h"


NS_ASSUME_NONNULL_BEGIN

@interface Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest;

@property (nullable, nonatomic, retain) NSSet<My_Ent *> *_u;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)add_uObject:(My_Ent *)value;
- (void)remove_uObject:(My_Ent *)value;
- (void)add_u:(NSSet<My_Ent *> *)values;
- (void)remove_u:(NSSet<My_Ent *> *)values;

@end

NS_ASSUME_NONNULL_END
