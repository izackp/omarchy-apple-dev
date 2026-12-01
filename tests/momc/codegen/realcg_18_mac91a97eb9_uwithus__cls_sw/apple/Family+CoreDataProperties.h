//
//  Family+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Family+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Family (CoreDataProperties)

+ (NSFetchRequest<Family *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, retain) NSSet<User *> *adults;
@property (nullable, nonatomic, retain) NSSet<Child *> *children;
@property (nullable, nonatomic, retain) NSSet<Child *> *connectedChildren;
@property (nullable, nonatomic, retain) NSSet<Family *> *connectedFamilies;
@property (nullable, nonatomic, retain) NSSet<Family *> *connectionsPendingFor;
@property (nullable, nonatomic, retain) NSSet<Family *> *pendingFamilyConnections;

@end

@interface Family (CoreDataGeneratedAccessors)

- (void)addAdultsObject:(User *)value;
- (void)removeAdultsObject:(User *)value;
- (void)addAdults:(NSSet<User *> *)values;
- (void)removeAdults:(NSSet<User *> *)values;

- (void)addChildrenObject:(Child *)value;
- (void)removeChildrenObject:(Child *)value;
- (void)addChildren:(NSSet<Child *> *)values;
- (void)removeChildren:(NSSet<Child *> *)values;

- (void)addConnectedChildrenObject:(Child *)value;
- (void)removeConnectedChildrenObject:(Child *)value;
- (void)addConnectedChildren:(NSSet<Child *> *)values;
- (void)removeConnectedChildren:(NSSet<Child *> *)values;

- (void)addConnectedFamiliesObject:(Family *)value;
- (void)removeConnectedFamiliesObject:(Family *)value;
- (void)addConnectedFamilies:(NSSet<Family *> *)values;
- (void)removeConnectedFamilies:(NSSet<Family *> *)values;

- (void)addConnectionsPendingForObject:(Family *)value;
- (void)removeConnectionsPendingForObject:(Family *)value;
- (void)addConnectionsPendingFor:(NSSet<Family *> *)values;
- (void)removeConnectionsPendingFor:(NSSet<Family *> *)values;

- (void)addPendingFamilyConnectionsObject:(Family *)value;
- (void)removePendingFamilyConnectionsObject:(Family *)value;
- (void)addPendingFamilyConnections:(NSSet<Family *> *)values;
- (void)removePendingFamilyConnections:(NSSet<Family *> *)values;

@end

NS_ASSUME_NONNULL_END
